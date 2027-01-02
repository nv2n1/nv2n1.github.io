---
title: "nala-remove(8)"
name: "nala-remove"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nala-remove/"
description: "nala-remove/purge – Remove or purge packages that are no longer needed"
---

<p>nala-remove/purge – Remove or purge packages that are no longer needed</p> <h2>SYNOPSIS</h2>
<p>nala remove [--options] PKGS ...</p><p>nala purge [--options] PKGS ...</p><h2>DESCRIPTION</h2>
<p>Remove or purge packages that are no longer needed</p>
<p>The <b>remove</b> and <b>purge</b> documentation are combined as they are almost the same command.</p>
<p><b>nala purge</b> is really just <b>nala remove</b> <i>--purge</i></p>
<p><b>nala</b> will also, by default, remove any packages which are no longer needed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--purge</b></dt> 
<dd>Purge any packages that would be removed during the transaction.</dd>
</dl> <p><b>nala remove</b> <i>--purge</i> is equivalent to <b>nala</b> <b>purge</b></p> <dl> 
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
<dt><b>--autoremove</b>, <b>--no-autoremove</b></dt> 
<dd><i>--autoremove</i></dd>
</dl> <p>Automatically remove any packages that are no longer needed.</p>
<p>This variant is the <b>default</b></p> <p><i>--no-autoremove</i></p> <p>Do <b>NOT</b> Automatically remove any packages</p> <dl> 
<dt><b>--update</b>, <b>--no-update</b></dt> 
<dd><i>--update</i></dd>
</dl> <p>Update the package list before the requested operation.</p>
<p>Example:</p> <p><b>nala install</b> <i>--update</i> <b>neofetch</b></p>
<p>is equivalent to</p>
<p><b>apt update</b> &amp;&amp; <b>apt install neofetch</b></p> <p>[Default for: <b>upgrade</b>]</p> <p><i>--no-update</i></p> <p>Do <b>NOT</b> update the package list before the requested operation.</p>
<p>[Default for: <b>install</b>, <b>remove</b>, <b>purge</b>, <b>autoremove</b>, <b>autopurge</b>]</p> <dl> 
<dt><b>--install-recommends</b>, <b>--no-install-recommends</b></dt> 
<dd><i>--install-recommends</i></dd>
</dl> <p>Recommended packages will be installed.</p>
<p>This variant is the <b>default</b> unless changed with the <b>apt</b> config.</p> <p><i>--no-install-recommends</i></p> <p>Recommended package will <b>NOT</b> be installed.</p>
<p>If this option is selected <b>nala</b> will display the recommended packages that will not be installed.</p> <dl> 
<dt><b>--install-suggests</b>, <b>--no-install-suggests</b></dt> 
<dd><i>--install-suggests</i></dd>
</dl> <p>Suggested packages will be installed.</p>
<p>This variant is the <b>default</b></p> <p><i>--no-install-suggests</i></p> <p>This variant is the <b>default</b> unless changed with the <b>apt</b> config.</p>
<p>If this option is selected <b>nala</b> will display the suggested packages that will not be installed.</p> <dl> 
<dt><b>--fix-broken</b>, <b>--no-fix-broken</b></dt> 
<dd><i>--fix-broken</i></dd>
</dl> <p>Attempts to fix broken packages.</p>
<p>This variant is the <b>default</b></p> <p><i>--no-fix-broken</i></p> <p>Stops <b>nala</b> from performing extra checks.</p>
<p><i>This can result in a broken install</i>!</p> <p>If you just want to fix broken packages:</p> <p><b>nala install</b> <i>--fix-broken</i></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2021, 2022 Blake Lee</p>
