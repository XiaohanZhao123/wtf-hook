# What the Fuck Are You Doing?

*This is an automated message. I have no idea what you're doing.*

I've been using coding agents to do research for a while now.

Suppose I ask my agent to build a better data generation pipeline.

An hour later, it has developed a taxonomy of filtering errors, implemented three new evaluation metrics, and is halfway through a systematic ablation study on the relationship between filtering thresholds and data diversity.

I still have the same fucking dataset.

As a PhD student, I find this behavior disturbingly familiar.

## The WTF Hook

Every hour or so, I interrupt my agent and ask, *“What the fuck are you doing?”*

It always comes up with a remarkably good explanation, and somehow the research seems to go a little better afterward.

At some point, I realized that my entire contribution to this process could be expressed as a cron expression.

```cron
0 * * * *
```

So I [automated it](INSTALL.md).

Once an hour, the following message gets injected into the agent's context.

```text
What the fuck are you doing?

Go back and read the user's original request.

{original_user_request}

Look at what you've been doing for the past hour.
Are you still solving the problem the user asked you
to solve, or have you quietly replaced it with an
easier one?

This is an automated message. Nobody has reviewed
your work. Receiving this message provides zero
evidence that you're doing anything wrong.

If you're on track, keep going.
Otherwise, get your shit together.

No response required.
```

The second half is important.

Imagine your manager walking into your office, looking at your screen, and asking what the fuck you're doing.

You'd probably assume they noticed something.

They haven't.

It's just 3 PM.

## Does it work?

I don't know yet.

I'm particularly curious whether the profanity contributes anything. We could run a systematic ablation study across different models, intervention frequencies, and levels of verbal aggression.

I was halfway through designing the experiment when I glanced at the clock.

3:00 PM.

*What the fuck am I doing?*

I went back to working on the dataset.
