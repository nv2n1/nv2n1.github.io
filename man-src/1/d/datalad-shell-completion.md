---
title: "datalad-shell-completion(1)"
name: "datalad-shell-completion"
section: "1"
letter: "d"
url: "/docs/linux/man/1-datalad-shell-completion/"
description: "datalad shell-completion – display shell script for enabling shell completion for DataLad."
---

<p><b>datalad shell-completion</b> - display shell script for enabling shell completion for DataLad.</p> <h2>SYNOPSIS</h2>
<pre><code>datalad shell-completion [-h] [--version]</code></pre><h2>DESCRIPTION</h2>
<p>Output of this command should be &quot;sourced&quot; by the bash or zsh to enable shell completions provided by argcomplete.</p>
<p>Example:</p>
<p> <br/> $ source &lt;(datalad shell-completion) <br/> $ datalad --&lt;PRESS TAB to display available option&gt;</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b>, <b>--help-np</b></dt> 
<dd>show this help message. --help-np forcefully disables the use of a pager for displaying the help message</dd> 
<dt><b>--version</b></dt> 
<dd>show the module and its version which provides the command</dd>
</dl> <h2>AUTHORS</h2><p> datalad is developed by The DataLad Team and Contributors &lt;team@datalad.org&gt;.</p>
