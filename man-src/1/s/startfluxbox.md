---

title: "startfluxbox(1)"
name: "startfluxbox"
section: "1"
letter: "s"
url: "/docs/linux/man/1-startfluxbox/"
description: "startfluxbox – start a fluxbox session"
---

<p>startfluxbox – start a fluxbox session</p> <h2>SYNOPSIS</h2>
<pre><code>startfluxbox</code></pre><h2>DESCRIPTION</h2>
<p><b>startfluxbox</b> is a script which runs the file <b>~/.fluxbox/startup</b> If it doesn’t exist it will be generated.</p>
<p><b>startfluxbox</b> should be started from your <b>~/.xinitrc</b> if you use startx, or <b>~/.xsession</b> if you run a display manager, like xdm.</p> <h2>FILES</h2>
<p><b>~/.fluxbox/startup</b></p>
<p>This file contains all commands that should be executed before fluxbox is started. The initial file contains helpful comments for beginners. It also starts fluxbox.</p> <h2>EXAMPLES</h2>
<p>The default <b>~/.fluxbox/startup</b> is as follows:</p>
 <pre>#!/bin/sh
#
# fluxbox startup-script:
#
# Lines starting with a '#' are ignored.
# Change your keymap:
xmodmap &quot;$HOME/.Xmodmap&quot;
# Applications you want to run with fluxbox.
# MAKE SURE THAT APPS THAT KEEP RUNNING HAVE AN ''&amp;'' AT THE END.
#
# unclutter -idle 2 &amp;
# wmnd &amp;
# wmsmixer -w &amp;
# idesk &amp;
# And last but not least we start fluxbox.
# Because it is the last app you have to run it with ''exec'' before it.
exec fluxbox
# or if you want to keep a log:
# exec fluxbox -log &quot;$fluxdir/log&quot;</pre> <p>If you need to start applications after fluxbox, you can change the <b>exec fluxbox</b> line above to something like this:</p>
 <pre>exec fluxbox &amp;
fbpid=$!
sleep 1
{
    xsetroot -cursor_name left_ptr -fg white -bg black &amp;
    ipager &amp;
    gkrellm2 &amp;
} &amp;
wait $fbpid</pre> <p>So xsetroot, ipager, and gkrellm2 will all be started after fluxbox, after giving fluxbox 1 second to startup.</p>
<p>For more details on what else you can do in this script, see <b><a href="/docs/linux/man/1-sh/">sh</a>(1)</b>, or the documentation for your shell.</p> <h2>AUTHORS</h2>
<p>The author of <b><a href="/docs/linux/man/1-startfluxbox/">startfluxbox</a>(1)</b> is Han Boetes &lt;han at fluxbox.org&gt;</p>
<p>This manpage was converted to asciidoc format by Jim Ramsay &lt;i.am at jimramsay.com&gt; for fluxbox-1.1.2</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-fluxbox/">fluxbox</a>(1)</p> <h2>AUTHOR</h2>
<p><b>Jim Ramsay</b> &lt;i.am@jimramsay.com&gt;</p>
<p>Author.</p>
