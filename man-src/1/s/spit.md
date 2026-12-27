---
title: "spit(1)"
name: "spit"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spit/"
description: "spit – translate some text through a Large Language Model"
---

<p>spit – translate some text through a Large Language Model</p> <h2>SYNOPSIS</h2>
<pre><code>spit [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p>Passes standard input to a Large Language Model (LLM) instance and prints the response. With the <b>--to</b> option, it translates standard input to the specified language through a Large Language Model (LLM) and prints the translation.</p>
<p>Warning: The output might not be what you expect. It might be of the wrong form, be of poor quality, or reflect some biases.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--species</b>=<i>TYPE</i></dt> 
<dd>Specifies the type of LLM. The default and only valid value is 'ollama'.</dd> 
<dt><b>--url</b>=<i>URL</i></dt> 
<dd>Specifies the URL of the server that runs the LLM.</dd> 
<dt><b>-m</b>, <b>--model</b>=<i>MODEL</i></dt> 
<dd>Specifies the model to use.</dd> 
<dt><b>--to</b>=<i>LANGUAGE</i></dt> 
<dd>Specifies the target language.</dd> 
<dt><b>--prompt</b>=<i>TEXT</i></dt> 
<dd>Specifies the prompt to use before standard input. This option overrides the <b>--to</b> option.</dd> 
<dt><b>--postprocess</b>=<i>COMMAND</i></dt> 
<dd>Specifies a command to post-process the output.</dd>
</dl>
<p>Informative output:</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display this help and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Output version information and exit.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Bruno Haible.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs in the bug tracker at &lt;https://savannah.gnu.org/projects/gettext&gt; or by email to &lt;bug-gettext@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2025-2026 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>spit</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>spit</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info spit</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
