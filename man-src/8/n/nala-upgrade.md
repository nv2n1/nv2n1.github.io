---
title: "nala-upgrade(8)"
name: "nala-upgrade"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nala-upgrade/"
description: "nala-upgrade – Update the package list and upgrade the system"
---

<p>nala-upgrade – Update the package list and upgrade the system</p> <h2>SYNOPSIS</h2>
<pre><code>nala upgrade [--options]</code></pre><h2>DESCRIPTION</h2>
<p>There are 3 modes to an upgrade with apt.</p> <dl> 
<dt>Only Upgrade packages, do NOT Install or Remove any packages.</dt> 
<dd>(<b>nala upgrade</b> / <b>apt-get upgrade</b>)</dd> 
<dt>Upgrade and Install NEW packages if required, but do NOT remove any.</dt> 
<dd>(<b>apt upgrade</b>)</dd>
</dl> <p><b>python3-apt</b> does not support this mode, there is no <b>nala</b> equivalent.</p> <dl> 
<dt>Upgrade and Install NEW packages and Remove packages if necessary.</dt> 
<dd>(<b>nala full-upgrade</b> / <b>apt full-upgrade</b> / <b>apt-get dist-upgrade</b>)</dd>
</dl> <p>By default <b>nala</b> will only upgrade packages and autoremove.</p>
<p>Some upgrades, such as getting a new release <b>nala</b> may need to install or remove packages. This can be handled using the <i>--full</i> switch as below, or using <b>upgrade</b> aliases like <b>nala dist-upgrade</b> or <b>nala full-upgrade</b></p>
<dl> 
<dt>If you are just looking to update the package cache and not actually perform an upgrade you can use:</dt> 
<dd><b>nala update</b></dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--exclude</b></dt> 
<dd>Specify packages to exclude during upgrade. Accepts globs*</dd>
</dl> <dl> 
<dt><i>--exclude</i> only takes one package as an argument, but can be specified multiple times:</dt> 
<dd><b>nala upgrade</b> <i>--exclude</i> <b>apt</b> <i>--exclude</i> <b>dpkg</b></dd>
</dl>
<p>NOTE: Due to the way that excusions are handled, you may want to additionally supply <i>--no-full</i> to ensure <b>Nala</b> doesn't remove packages you plan to keep.</p> <dl> 
<dt><b>--full</b>, <b>--no-full</b></dt> 
 
<dt><i>--full</i></dt> 
<dd>This will run the equivalent of <b>apt full-upgrade</b></dd> 
<dt><i>--no-full</i></dt> 
<dd>This will run the equivalent of <b>apt-get upgrade</b></dd>
</dl> <p>This variant is the <b>default</b></p> <dl> 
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
