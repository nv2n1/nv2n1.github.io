---

title: "bombardment(1)"
name: "bombardment"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bombardment/"
description: "bombardment - Run siege with an ever-increasing number of users SYNOPSIS bombardment [urlfile] [clients] [increment] [trials] [delay] bombardment urls.txt 5..."
---

bombardment - Run siege with an ever-increasing number of users 

<h3>SYNOPSIS</h3>

 bombardment [urlfile] [clients] [increment] [trials] [delay] bombardment urls.txt 5 10 20 1

<h2>DESCRIPTION</h2>

 bombardment is part of the <tt>siege</tt> distribution. It calls <tt>siege</tt> with an initial number of clients. When that run finishes, it immediately calls siege again with that number of clients plus the increment. It does this the number of times specified in the fourth argument.

<h2>OPTIONS</h2>

 urlfile 
&nbsp;The name of the file containing one or more URLs for siege to test. 

 clients 
&nbsp;The initial number of clients to be used on the first run. 

 increment 
&nbsp;The number of clients to add to each ensuing run. 

 trials 
&nbsp;The number of times to run siege. 

 delay 
&nbsp;The is the amount of time, in seconds, that each client will wait 
&nbsp;between requests.&nbsp;&nbsp;The&nbsp;<tt>siege</tt>&nbsp;default is overridden by bombardment

<h2>SEE ALSO</h2>

 <i><a HREF="/docs/linux/man/1-siege/">siege</a></i>(1), <i><a HREF="/docs/linux/man/1-siege2csv/">siege2csv</a></i>(1)

<h2>AUTHOR</h2>

 Written by Peter Hutnick, et al. 



<dt><a HREF="#lbAD">DESCRIPTION</a>
</dt><dt><a HREF="#lbAE">OPTIONS</a>
</dt><dt><a HREF="#lbAF">SEE ALSO</a>
</dt><dt><a HREF="#lbAG">AUTHOR</a>
</dt></dl>
