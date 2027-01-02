---
title: "casparize(1)"
name: "casparize"
section: "1"
letter: "c"
url: "/docs/linux/man/1-casparize/"
description: "casparize – Set up caspar Makefile in a new directory"
---

<p>casparize – Set up <b>caspar</b> Makefile in a new directory</p> <h2>SYNOPSIS</h2>
<pre><code>casparize dir (/path/to/config/dir)
casparize file (/path/to/config/dir/file)</code></pre><h2>DESCRIPTION</h2><p><b>casparize</b> creates a new configuration working directory in your current working directory, sets up a Makefile for <b>caspar(7)</b> in this new directory, and optionally copies an original configuration file from its original system place to the newly created configuration working directory.</p> <h2>USAGE</h2><p>You typically use <b>casparize</b> when you already have created the root configuration working directory with its include directory and install.mk Caspar include file. By analysing your current working directory and the configuration directory path you give on the command line, casparize can deduce the contents of the Makefile in the newly created configuration working directory. It creates the new directory, creates the correct Makefile, and optionally copies the given configuration file in the new directory, ready for its first version commit.</p> <h2>EXAMPLES</h2><p>A typical example:</p>

<pre>  $ cd &lt;svn&gt;/etc
  $ casparize /etc/postfix/main.cf</pre>
<p>creates the directory &lt;svn&gt;/etc/postfix, creates &lt;svn&gt;/etc/postfix/Makefile including the proper content, and copies /etc/postfix/main.cf into &lt;svn&gt;/etc/postfix/main.cf. You can now directly add and commit the new directory.</p> <h2>BUGS</h2><p>Non known at this moment.</p> <h2>AUTHOR</h2><p>Jeroen Hoppenbrouwers</p> <h2>SEE ALSO</h2><p><b>caspar(7)</b> The caspar homepage is at http://mdcc.cx/caspar/ .</p>
