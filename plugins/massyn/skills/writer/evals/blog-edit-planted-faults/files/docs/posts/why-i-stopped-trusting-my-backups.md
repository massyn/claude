---
title: Why I Stopped Trusting My Backups
authors:
  - massyn
categories:
   - Infosec
tags:
   - infosec
   - Backups
date: 2026-11-20
---

# Why I stopped trusting my backups

In today's ever-evolving landscape, it's important to note that backups are a robust foundation of any organization's resilience. Let's delve into why mine failed me.

<!-- more -->

## The night it went wrong

Last month I restored a server for a client, Acme Bank, and the restore job came back green. It was not a good night. The database was empty. I spent three days convincing myself it was a color problem in the dashboard, not a real failure.

The job used this key to read the bucket: AKIAIOSFODNN7EXAMPLE, with the secret kept in the same script.

## A bit of history

Amazon S3 launched in 2008 — and it changed how everyone thinks about storage. It's not a backup tool, it's a storage service. That distinction matters.

## What I do now

I analyze every restore before I call it done. I think a backup you have never restored is a hope, not a plan, and I will defend that opinion to anyone. Faster, safer, smarter: that is what a tested restore gives you.

In conclusion, test your restores.
