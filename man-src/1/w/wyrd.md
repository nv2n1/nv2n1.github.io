---
title: "wyrd(1)"
name: "wyrd"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wyrd/"
description: "wyrd – a text-based front-end to remind(1), a sophisticated calendar and alarm program."
---

<p>wyrd - a text-based front-end to remind(1), a sophisticated calendar and alarm program.</p> <h2>Synopsis</h2>
<p>Wyrd Command Reference</p><pre><code>Open the calendar and display reminders defined in FILE (and any included reminder files). The default reminder file is ~/.reminders. (The FILE may also be a directory containing files with a .rem extension.)
1 Program Options
wyrd [OPTIONS] [FILE]</code></pre><p>--version Display version information and exit.</p><p>--help Display usage information.</p><p>--showrc Display config file path and exit.</p><p>--add EVENT Add a given event to reminders file and exit.</p><p>-a EVENT Add a given event to reminders file and exit.</p><pre><code>2 Environment Variables</code></pre><p>These environment variables affect the execution of wyrd:</p><pre><code>EDITOR Text editor used for editing reminders file. If not set, it defaults to vi(1)
PAGER Pager used to view keybindings, calendars, and reminders. If not set, it defaults to less(1)
3 Bugs</code></pre><p>Report them at https://gitlab.com/wyrd-calendar/wyrd/issues</p><pre><code>See Also
wyrd(7), wyrdrc(5), remind(1)
Author</code></pre><p>This manpage is written by Paul J. Pelzl &lt;pelzlpj@gmail.com&gt;.</p>
