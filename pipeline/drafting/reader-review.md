# Cold-reader review

A **cold reader** knows nothing of the interview, the tickets, or the client. The drafting
agent always knows too much, so it cannot see the gaps itself. Before Yvette reads a draft,
dispatch a subagent with only the draft and this file. It returns one line per finding:
`<section or quote>: <rule> — <fix>`. Done when every rule below has been applied to every
section.

These rules come from Yvette's feedback on past drafts. Each names what she asked for.

## Grounding

- **Introduce before use.** Every named system (the factory, the bot, an internal tool) gets
  one plain sentence on what it is and does before the text relies on it. The first
  paragraph must make sense to someone who has read nothing else.
- **Generic names.** Client and internal project names become a role ("an update bot"), not
  a codename.

## Altitude

- Detail stays at the altitude of the thesis. Class names, parameters, and "added a test for
  each change" pull the reader into implementation. Keep a detail only when it is the point
  (the 1,000 channels, the `ratelimited` DM).
- A fix or how-to section serves the thesis, not the fix. Ask what the section shows about
  the argument (for example, the person's role in the loop) and cut the steps that don't.

## Argument

- **Argue necessity.** When the piece lists what people must do, say why it is needed, not
  only that it exists. A question and its answer works well ("Do we really need an admin
  here? Yes, because...").
- **Concrete mechanism.** Explain a concept by how it behaves ("a gate is binary: until it
  opens, nothing behind it starts"). Yvette called this kind of line 直觀.
- **Outside evidence.** A claim bigger than one story gets evidence from other teams or data,
  with links. Never invent a number.
- **Every quote earns its place.** The sentence before a quote says why it is there.

## Flow

- **Bridge sections.** When one paragraph ends and the next changes topic, add a bridge,
  often a question ("So what went wrong?").
- **The ending adds value.** Close on what the piece means for the reader or where things are
  going, then one golden line. A callback works only if the opening set it up; a line the
  reader cannot place reads as "out of nowhere".

## Visuals

- A new concept the reader must hold (a pipeline, a flow) gets a diagram where it is
  introduced.
- Diagrams in one post share a style but must be told apart at a glance: different titles,
  grouping boxes, and icons for real products.

## Title

- Offer English titles in common viral shapes (first-person experience, contrast, list of
  what you get, curiosity gap) alongside plain ones. Yvette picks.
