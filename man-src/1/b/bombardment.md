---

title: "bombardment(1)"
name: "bombardment"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bombardment/"
description: "bombardment – Run siege with an ever-increasing number of users"
---

<p>bombardment – Run siege with an ever-increasing number of users</p> <h3>SYNOPSIS</h3>
<p>bombardment [urlfile] [clients] [increment] [trials] [delay] bombardment urls.txt 5 10 20 1</p> <h2>DESCRIPTION</h2>
<p>bombardment is part of the siege distribution. It calls siege with an initial number of clients. When that run finishes, it immediately calls siege again with that number of clients plus the increment. It does this the number of times specified in the fourth argument.</p> <h2>OPTIONS</h2>
<p>urlfile <br/> The name of the file containing one or more URLs for siege to test.</p>
<p>clients <br/> The initial number of clients to be used on the first run.</p>
<p>increment <br/> The number of clients to add to each ensuing run.</p>
<p>trials <br/> The number of times to run siege.</p>
<p>delay <br/> The is the amount of time, in seconds, that each client will wait <br/> between requests. The siege default is overridden by bombardment</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-siege/">siege</a></b>(1), <b><a href="/docs/linux/man/1-siege2csv/">siege2csv</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Written by Peter Hutnick, et al.</p>
