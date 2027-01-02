---
title: "nala-update(8)"
name: "nala-update"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nala-update/"
description: "nala-update – Update the list of available packages"
---

<p>nala-update – Update the list of available packages</p> <h2>SYNOPSIS</h2>
<pre><code>nala update [--options]</code></pre><h2>DESCRIPTION</h2>
<p><b>nala</b> will update the list of available packages.</p>
<p>This command is identical to the <b>apt</b> variant, but the output is formatted differently</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--debug</b></dt> 
<dd>Print helpful information for solving issues. If you're submitting a bug report try running the command again with <i>--debug</i> and providing the output to the devs, it may be helpful.</dd> 
<dt><b>--raw-dpkg</b></dt> 
<dd>Force <b>nala</b> not to format <b>dpkg</b> output.</dd>
</dl> <p>This disables all formatting and it would look as if you were using <b>apt</b>.</p>
<p>A more indepth explanation for what this switch does, <b>nala</b> will fork a tty instead of a pty for <b>dpkg</b>.</p>
<p><b>nala</b> will also not display a progress bar for <b>dpkg</b> with this turned on. Additionally the language of the output will not be forced into English for this mode.</p> <dl> 
<dt><b>-o</b>, <b>--option</b></dt> 
<dd>Set options to pass through to <b>apt</b>, <b>nala</b>, or <b>dpkg</b>.</dd>
</dl> <dl> 
<dt>Example:</dt> 
<dd>Force <b>dpkg</b> to install new config files without prompting:</dd>
</dl> <p><b>nala install --option</b> <i>Dpkg::Options::=&quot;--force-confnew&quot;</i></p> <p>Disable scrolling text for <b>nala</b></p> <p><b>nala install --option</b> <i>Nala::scrolling_text=&quot;false&quot;</i></p> <p>Allow <b>nala</b> to <b>update</b> unauthenticated repositories:</p> <p><b>nala install --option</b>* <i>APT::Get::AllowUnauthenticated=&quot;true&quot;</i></p> <dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Disable scrolling text and print extra information</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Shows this man page.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2021, 2022 Blake Lee</p>
