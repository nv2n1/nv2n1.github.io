---
title: "pastebinit(1)"
name: "pastebinit"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pastebinit/"
description: "pastebinit – command-line pastebin client"
---

<p>pastebinit – command-line pastebin client</p> <h2>SYNOPSIS</h2>
<pre><code>pastebinit [OPTION...] [FILE...]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>pastebinit</b> commands.</p>
<p><b>pastebinit</b> reads text and sends it to a &quot;pastebin&quot; on the internet, returning the URL to the user.</p>
<p>It allows the text to be passed through a pipe (|) or from files as arguments.</p> <h2>OPTIONS</h2> <h3>General arguments</h3>
<p><b>-b </b><b>[pastebin]</b> (default is distro-specific with a fallback to bpa.st)</p>

<p><b>-i </b><b>[input file]</b></p>

<p><b>-l</b> List all supported pastebins</p>

<p><b>-E</b> Print the content to stdout too</p>

<p><b>-h</b> Print the help screen</p>

<p><b>-v</b> Print the version number</p>

<p><b>-V</b> Print verbose output to stderr</p>
 <h3>Optional arguments (not supported by all pastebins)</h3>
<p><b>-a </b><b>[author]</b> (default: $USER)</p>

<p><b>-t </b><b>[title of paste]</b> (default: none)</p>

<p><b>-f </b><b>[format of paste]</b> (default: text)</p>

<p><b>-P </b><b>[private level]</b> (default: 1)</p>

<p><b>-e </b><b>[expiry of paste]</b> (default: none)</p>

<p><b>-u </b><b>[username]</b> (default: none)</p>

<p><b>-p </b><b>[password]</b> (default: none)</p>
 <h2>CONFIGURATION FILES</h2>
<p>If a <i>~/.pastebinit.xml</i> file is found in the user's home directory, <b>pastebinit</b> will use it for its configuration.</p>
<p>Here's an example file:</p>
 <pre>&lt;pastebinit&gt;
    &lt;pastebin&gt;paste.ubuntu.com&lt;/pastebin&gt;
    &lt;author&gt;Stephane Graber&lt;/author&gt;
    &lt;format&gt;text&lt;/format&gt;
    &lt;private&gt;1&lt;/private&gt;
    &lt;expiry&gt;&lt;/expiry&gt;
&lt;/pastebinit&gt;
    </pre> <p>Similarly, pastebin configuration files can be put under a <i>~/.pastebin.d</i> directory to override the specific options of those.</p>
<p>XDG config and data locations are also supported for these two.</p> <h2>AUTHORS</h2>
<p><b>pastebinit</b> is currently written by Stephane Graber.</p>
<p>username, password, format, title, arguments and redirect support added by Daniel Bartlett.</p>
<p>Website: https://launchpad.net/pastebinit</p>
<p>E-mail: stgraber@ubuntu.com</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2014 Stephane Graber</p>
