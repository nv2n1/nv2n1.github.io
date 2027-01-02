---
title: "nala-autoremove(8)"
name: "nala-autoremove"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nala-autoremove/"
description: "nala-autoremove/autopurge – Autoremove or Autopurge packages that are no longer needed"
---

<p>nala-autoremove/autopurge – Autoremove or Autopurge packages that are no longer needed</p> <h2>SYNOPSIS</h2>
<p>nala autoremove [--options]</p><p>nala autopurge [--options]</p><h2>DESCRIPTION</h2>
<p>Automatically remove or purge any packages that are no longer needed.</p>
<p>Packages that are no longer needed are usually dependencies that were automatically installed and no package depends on them any longer.</p>
<p>The <b>autoremove</b> and <b>autopurge</b> documentation are combined as they are almost the same command.</p>
<p><b>nala autopurge</b> is really just <b>nala autoremove</b> <i>--purge</i></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--config</b></dt> 
<dd>Purge configuration files for packages that are no longer installed.</dd> 
<dt><b>--purge</b></dt> 
<dd>Purge any packages that would removed during the transaction.</dd> 
<dt><b>--debug</b></dt> 
<dd>Print helpful information for solving issues. If you're submitting a bug report try running the command again with <i>--debug</i> and providing the output to the devs, it may be helpful.</dd> 
<dt><b>--raw-dpkg</b></dt> 
<dd>Force <b>nala</b> not to format <b>dpkg</b> output.</dd>
</dl> <p>This disables all formatting and it would look as if you were using <b>apt</b>.</p>
<p>A more indepth explanation for what this switch does, <b>nala</b> will fork a tty instead of a pty for <b>dpkg</b>.</p>
<p><b>nala</b> will also not display a progress bar for <b>dpkg</b> with this turned on. Additionally the language of the output will not be forced into English for this mode.</p> <dl> 
<dt><b>-d</b>, <b>--download-only</b></dt> 
<dd>Packages are only retrieved, not unpacked or installed.</dd> 
<dt><b>--remove-essential</b></dt> 
<dd>Allow the removal of essential packages.</dd>
</dl> <p>This is very dangerous, but we thought you should have the option.</p> <p><b>--assume-yes</b>, <b>--assume-no</b></p> <p><i>-y</i>, <i>--assume-yes</i></p> <p>Automatically select <i>yes</i> for any prompts which may need your input.</p>
<p>If the configuration option <i>assume_yes</i> is true, this switch will set it back to default behavior</p> <p><i>-n</i>, <i>--assume-no</i></p> <p>Automatically select <i>no</i> for any prompts which may need your input.</p> <p><b>--simple</b>, <b>--no-simple</b></p> <p><i>--simple</i></p> <p>Show a more simple and condensed transaction summary.</p> <p><i>--no-simple</i></p> <p>Show the standard table transatction summary with more information.</p>
<p>This variant is the <b>default</b></p> <dl> 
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
<dt><b>--update</b>, <b>--no-update</b></dt> 
<dd><i>--update</i></dd>
</dl> <p>Update the package list before the requested operation.</p>
<p>Example:</p> <p><b>nala install</b> <i>--update</i> <b>neofetch</b></p>
<p>is equivalent to</p>
<p><b>apt update</b> &amp;&amp; <b>apt install neofetch</b></p> <p>[Default for: <b>upgrade</b>]</p> <p><i>--no-update</i></p> <p>Do <b>NOT</b> update the package list before the requested operation.</p>
<p>[Default for: <b>install</b>, <b>remove</b>, <b>purge</b>, <b>autoremove</b>, <b>autopurge</b>]</p> <dl> 
<dt><b>--fix-broken</b>, <b>--no-fix-broken</b></dt> 
<dd><i>--fix-broken</i></dd>
</dl> <p>Attempts to fix broken packages.</p>
<p>This variant is the <b>default</b></p> <p><i>--no-fix-broken</i></p> <p>Stops <b>nala</b> from performing extra checks.</p>
<p><i>This can result in a broken install</i>!</p> <p>If you just want to fix broken packages:</p> <p><b>nala install</b> <i>--fix-broken</i></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2021, 2022 Blake Lee</p>
