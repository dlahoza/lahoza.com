---
title: "Forget Riemann, watch the factoring"
date: 2026-11-25
tags: ["ai", "math", "cryptography", "security"]
summary: "A rumor says AI labs can factor in polynomial time. Google posted a real factoring paper the same day. Here's what's true, what isn't, and why factoring matters more than the Riemann proof."
---

On the evening of 24 November, a reader in the comments of Scott Aaronson's [blog](https://scottaaronson.blog/) asked him about a rumor. Aaronson is a theoretical computer scientist at UT Austin who spent two years working at OpenAI. His answer, [comment #23](https://scottaaronson.blog/?p=10362#comment-2044495):

![Scott Aaronson, comment #23, 24 November 2026: "I've now heard many, many rumors that one or both labs are sitting on Factoring in P. I don't know how much to credit this. While I'm virtually certain that the labs are, indeed, sitting on one or more bombshells for cryptography, it's possible that the exact nature of those bombshells has gotten distorted via a game of Telephone."](aaronson-comment-23.jpg)

"Factoring in P" means a normal, non-quantum algorithm that splits a large number into its prime factors in polynomial time. RSA works because multiplying two big primes p and q is easy, while getting p and q back from N = p·q is not. The best known methods are faster than brute force but still hopeless at RSA key sizes. A polynomial-time algorithm would end that. It would break HTTPS certificates, code signing, SSH keys and a good part of banking in one go.

The next day Aaronson repeated the point in a post titled "[HOLY SHIT HOLY SHIT HOLY SHIT HOLY SHIT.](https://scottaaronson.blog/?p=10379)" He wrote that some of the new algorithms "will break currently deployed cryptosystems," and that he is "much, much less confident about the specific nature" of them. By then the comment had escaped. Posts in several languages were announcing that OpenAI or Anthropic had cracked RSA, and a Hacker News thread was titled "Rumors swirling that labs might have cracked Factoring in P."

It is easy to see why people believed it. In October, OpenAI and Anthropic both claimed refutations of the Exponential Time Hypothesis, a 27-year-old pillar of complexity theory, within hours of each other. On 23 November, Anthropic posted a Claude-written proof that [VP ≠ VNP](https://www.datacamp.com/blog/claude-claims-proof-of-valiants-conjecture-vp-vs-vnp), the algebraic cousin of P vs NP. OpenAI [posted its own](https://fourweekmba.com/ai-openai-posts-its-own-vp-vnp-proof-5-hours-after-anthropic/) about five hours later. The two labs now arrive at the same results almost in pairs. If one of them has factoring, the other probably does too.

And on 25 November, Google Research posted a real factoring paper.

## What Google actually published

On 25 November, Google Research [posted six papers](https://munderdiffl.in/blog/what-is-cogentic/) written by Cogentic, an agent system built on Gemini 4. The README says no human was involved "other than the initial prompt." One of the papers is titled "Unconditional Integer Factorization in Time L_N[1/3, O(1)]."

Here is what that means in plain terms. The fastest practical way to factor big numbers is the number field sieve, from the early 1990s. Everyone believed it runs in a certain time class, called L[1/3], but nobody could prove it. The proof rested on assumptions that looked true and were never established. The best proven bound was L[1/2], from Lenstra and Pomerance in 1992, which is much slower. Google's agent claims the first proof that factoring fits in the L[1/3] class with no unproven assumptions, closing a 34-year gap.

That is a beautiful result for mathematicians. It does nothing to your TLS certificate. The constant in Google's bound is 105. The sieve's is about 1.92. In practice the proven algorithm is astronomically slower than the one attackers already have, and the paper never mentions RSA. The Lean formalisation is reportedly done but not yet released, and no outside mathematician has checked the proof. A companion paper claims faster discrete logarithms in small-characteristic finite fields, which are not the ones that protect the internet either.

So the honest summary of this week is this. Google proved something people already believed, which is great for mathematics and irrelevant to security. Aaronson heard a rumor he himself won't vouch for, which would matter a great deal if true. Put the two side by side and you get "RSA is dead."

## Why factoring matters more than Riemann

Last week, when the Riemann hypothesis proof came out, one of the first questions online was whether it puts encryption at risk. It's a fair worry, since both are about prime numbers. The answer is almost certainly no.

Mathematicians have assumed the Riemann hypothesis is true for more than a century and built on top of it. Hundreds of theorems start with "assuming the Riemann hypothesis." A proof turns those into unconditional results. That is a huge event for number theory. It does not hand anyone a new algorithm. Anything that only works if Riemann is true was already being used as if it were true. The classic example is Gary Miller's primality test from 1976, which is deterministic if the generalised Riemann hypothesis holds. In practice nobody waited for the proof, and since 2002 the AKS test does the same job without it.

Factoring is different. A large share of the internet's security still rests on one practical bet: that nobody can factor a 2048-bit number in reasonable time. RSA signs software updates, TLS certificates, VPN handshakes, banking systems, smart cards. Nobody has proved factoring is hard. We only know that nobody has found a fast way to do it yet. If an AI lab found one, it would not just change a textbook. Every RSA key in the world would become readable at once, including the traffic people recorded years ago and saved for later.

And the threat was already coming from another direction. In May 2025, Craig Gidney at Google Quantum AI [estimated](https://blog.google/security/tracking-cost-of-quantum-factori/) that a quantum computer with under one million noisy qubits could break RSA-2048 in under a week. Six years earlier the estimate was 20 million. The hardware does not exist yet. The math keeps getting cheaper.

If the Riemann news made you nervous, I understand. But Riemann changes what mathematicians can prove. Factoring changes who can read your data.

## What we don't know

Nothing has been published that breaks RSA. Google's paper doesn't, and the factoring-in-P rumor has no public evidence behind it, only many people repeating what they heard. The calm move this week is the same one security teams were told to make years ago. Find where you use RSA and elliptic-curve keys, and plan the move to post-quantum algorithms. NIST's [final transition plan](https://labs.cloudsecurityalliance.org/research/csa-research-note-nist-ir8547-pqc-transition-20261030-csa-st/), published last month, deprecates RSA and elliptic-curve algorithms at every key size after 2030 and disallows them after 2035.

The part I can't resolve is Aaronson's. He is careful and he is not a hype merchant. He says he is virtually certain the labs are holding something in cryptography, and he says just as clearly that he doesn't know whether it is factoring. If it is real, it will not come out as a rumor on Reddit. It will come out as a paper, a patch, or an emergency advisory. Aaronson closed that part of his post by telling anyone worried about their crypto wallets to "go somewhere else for rumors about whether or not ECDSA is broken." I would add only that 2035 might turn out to be optimistic.
