---
title: "mprompt(1)"
name: "mprompt"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mprompt/"
description: "mprompt – simple prompt-based control for mpd"
---

<p>mprompt – simple prompt-based control for mpd</p> <h2>SYNOPSIS</h2>
<pre><code>mpompt [-s] [-m key=key] [-t n] [-f] [tty] [-T] [host]</code></pre><h2>DESCRIPTION</h2>
<p><b>mprompt</b> is a mpd client with a prompt-based interface. It is designed to be usable on a headless machine.</p>
<p>At the prompt, enter the name of a playlist, or part of the name of an album, artist, or song. Matching items will start playing. You can also paste in urls to stream.</p>
<p>(If the perl String::Approx module is available, it will be used to handle typos, etc in the names you enter.)</p>
<p>Use the left and right arrow keys to adjust volume, and the up and down arrow keys to move through the playlist.</p>
<p>The Tab and Enter keys can both be used to pause and unpause playback. (Enter toggles pause only if nothing has been entered at the prompt.)</p>
<p>Example of how to run mprompt in /etc/inittab:</p>

<pre>        1:2345:respawn:/usr/bin/mprompt /dev/tty1
</pre> <h2>OPTIONS</h2>
<dl> 
<dt>-s</dt> 
<dd>This option allows shell commands to be typed in to mprompt, to be run by whatever user it is running as. (Typically root if it is run from /etc/inittab). <p>To enter a shell command, type a &quot;!&quot;, followed by the command to run, followed by Enter.</p> </dd> 
<dt>-m key=key</dt> 
<dd>This option allows remapping keys. Any key can be remapped to any other key, which is useful to support keyboard with unusual key layouts, or missing keys. <p>For alphanumeric and punctuation keys, individual symbols can be remapped. For example, &quot;-m a=b&quot; will turn each entered &quot;a&quot; into &quot;b&quot;.</p> <p>For other keys, use the following names:</p> </dd>
</dl> <dl> 
<dt>&lt;return&gt;</dt> 
 
<dt>&lt;tab&gt;</dt> 
 
<dt>&lt;space&gt;</dt> 
 
<dt>&lt;up&gt;</dt> 
 
<dt>&lt;down&gt;</dt> 
 
<dt>&lt;left&gt;</dt> 
 
<dt>&lt;right&gt;</dt> 
 
<dt>&lt;backspace&gt;</dt> 

</dl> <p>For example, -m &quot;n=&lt;down&gt;&quot; will map the &quot;n&quot; key to the down arrow, causing that key to change to the next track; -m &quot;&lt;space&gt;=&lt;return&gt;&quot; will make the space bar act as a pause.</p>
<p>It's possible to swap keys too. For example, -m &quot;&lt;down&gt;=&lt;up&gt;&quot; -m &quot;&lt;up&gt;=&lt;down&gt;&quot;</p>
<p>A single key can also be bound to a series of keystrokes. For example, -m &quot;1=Mule Variations&lt;return&gt;&quot; will cause the &quot;1&quot; key to play the &quot;Mule Variations&quot; album, a nice choice.</p> <dl> 
<dt>-t n</dt> 
<dd>Adds a timeout, a specified number of seconds after which the entry on the command line will be cleared. Useful for headless systems, to avoid cat-on-keyboard confusing your later commands.</dd> 
<dt>-T</dt> 
<dd>Enables terse output mode. This mode tries to avoid displaying excessive or complex things, with the intent that mprompt's output can be piped into a speech synthesiser, such as espeak.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>vipl</b>(1) <b>mptoggle</b>(1) <b><a href="/docs/linux/man/1-mpd/">mpd</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Copyright 2009 Joey Hess &lt;joey@kitenet.net&gt;</p>
<p>Licensed under the GNU GPL version 2 or higher.</p>
<p>http://kitenet.net/~joey/code/mpdtoys</p>
