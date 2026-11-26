---
title: "Forget Riemann, watch the factoring"
date: 2026-11-25
tags: ["ai", "math", "cryptography", "security"]
summary: "A rumor says AI labs can factor in polynomial time. Google posted a real factoring paper the same day. Here's what's true, what isn't, and why factoring matters more than the Riemann proof."
---

On the evening of 24 November, someone in the comments on Scott Aaronson's [blog](https://scottaaronson.blog/) asked him about a rumor. Aaronson is a theoretical computer scientist at UT Austin, and he spent two years at OpenAI, so people listen when he talks about the labs. Here's his reply, [comment #23](https://scottaaronson.blog/?p=10362#comment-2044495):

![Scott Aaronson, comment #23, 24 November 2026: "I've now heard many, many rumors that one or both labs are sitting on Factoring in P. I don't know how much to credit this. While I'm virtually certain that the labs are, indeed, sitting on one or more bombshells for cryptography, it's possible that the exact nature of those bombshells has gotten distorted via a game of Telephone."](aaronson-comment-23.jpg)

"Factoring in P" would mean an ordinary, non-quantum algorithm that splits a big number into its prime factors in polynomial time. RSA depends on that being impossible in practice. Multiplying two large primes p and q is easy. Getting p and q back from N = p·q isn't. The best methods we have beat brute force, but they still struggle at real RSA key sizes. A polynomial-time algorithm would end that, and with it HTTPS certificates, code signing, SSH keys and a good part of banking.

The next day Aaronson came back to it in a post titled "[HOLY SHIT HOLY SHIT HOLY SHIT HOLY SHIT.](https://scottaaronson.blog/?p=10379)" He wrote that some of the new algorithms "will break currently deployed cryptosystems," and that he's "much, much less confident about the specific nature" of them. By then his comment had already gone viral. Posts in several languages said OpenAI or Anthropic had cracked RSA, and someone opened a Hacker News thread called "Rumors swirling that labs might have cracked Factoring in P."

I get why people believed it. In October, OpenAI and Anthropic both claimed to refute the Exponential Time Hypothesis, a 27-year-old pillar of complexity theory, within hours of each other. On 23 November, Anthropic posted a Claude-written proof that [VP ≠ VNP](https://www.datacamp.com/blog/claude-claims-proof-of-valiants-conjecture-vp-vs-vnp), the algebraic cousin of P vs NP. OpenAI [posted its own](https://fourweekmba.com/ai-openai-posts-its-own-vp-vnp-proof-5-hours-after-anthropic/) about five hours later. Lately these two labs keep landing on the same results at almost the same moment. If one of them has factoring, I'd bet the other does too.

Then, on 25 November, Google Research posted an actual factoring paper.

## What Google actually published

Google Research [put out six papers](https://munderdiffl.in/blog/what-is-cogentic/) written by Cogentic, an agent system built on Gemini 4. According to the README, no human was involved "other than the initial prompt." One of them is called "Unconditional Integer Factorization in Time L_N[1/3, O(1)]."

Some background. The fastest practical way to factor big numbers is the number field sieve, which dates from the early 1990s. Everyone believed it runs in a time class called L[1/3], but nobody could prove it, because the analysis leans on assumptions that look true and have never been established. The best proven bound was L[1/2], from Lenstra and Pomerance in 1992, which is much slower. Google's agent claims the first proof that factoring fits in L[1/3] with no unproven assumptions. If it holds, that closes a gap that has been open for 34 years.

For mathematicians that's a beautiful result. For your TLS certificate it changes nothing. The constant in Google's bound is 105, and the sieve's is about 1.92, so the proven algorithm is astronomically slower than what attackers already use. The paper doesn't mention RSA at all. The Lean formalisation is reportedly finished but not released, and no outside mathematician has checked the proof yet. A companion paper claims faster discrete logarithms in small-characteristic finite fields, and those aren't the fields that protect the internet either.

So Google proved something people already believed, which is great for mathematics and doesn't matter for security. Aaronson heard a rumor he won't vouch for himself, which would matter enormously if it's true. Put the two in the same news cycle and you get "RSA is dead."

## Why factoring matters more than Riemann

When the Riemann hypothesis proof came out last week, one of the first questions I saw was whether it puts encryption at risk. Fair question, since both are about primes. The answer is almost certainly no.

Mathematicians have assumed the Riemann hypothesis is true for more than a century and built on it. Hundreds of theorems start with "assuming the Riemann hypothesis," and a proof turns them into unconditional results. That's a huge event for number theory, but it gives nobody a new algorithm. Anything that only works if Riemann is true was already being used as if it were. The classic example is Gary Miller's primality test from 1976, which is deterministic if the generalised Riemann hypothesis holds. Nobody waited for the proof to use it, and since 2002 the AKS test does the same job without needing it.

Factoring is a different story. A big share of the internet's security still rests on one practical bet: that nobody can factor a 2048-bit number in reasonable time. RSA signs software updates, TLS certificates and VPN handshakes, and it sits inside banking systems and smart cards. Nobody has proved factoring is hard. We only know nobody has found a fast way to do it. If an AI lab has found one, every RSA key in the world becomes readable at once, including traffic that someone recorded years ago and kept for later.

The threat was already coming from another side, too. In May 2025, Craig Gidney at Google Quantum AI [estimated](https://blog.google/security/tracking-cost-of-quantum-factori/) that a quantum computer with under a million noisy qubits could break RSA-2048 in less than a week. Six years earlier the estimate was 20 million qubits. That machine doesn't exist yet, but every new paper makes it cheaper on paper.

So if the Riemann news made you nervous, I understand, but I'd point the worry somewhere else. Riemann changes what mathematicians can prove. Factoring would change who can read your data.

## What we don't know

Nothing published so far breaks RSA. Google's paper doesn't, and the factoring-in-P rumor has no public evidence behind it, just a lot of people repeating what they heard. The sensible move this week is the one security teams have been told to make for years: find where you use RSA and elliptic curves, and plan the move to post-quantum algorithms. NIST's [final transition plan](https://labs.cloudsecurityalliance.org/research/csa-research-note-nist-ir8547-pqc-transition-20261030-csa-st/), published last month, deprecates RSA and elliptic curves at every key size after 2030 and disallows them after 2035.

I understand why Aaronson is careful. He doesn't want to be the guy spreading hype. He's virtually certain the labs are holding something in cryptography, and he says plainly that he doesn't know whether it's factoring. If it's real, we won't learn about it from a Reddit thread. We'll learn about it from a paper or an emergency advisory. From my side, I would add only that 2035 might be very optimistic. And use elliptic curves where possible.
