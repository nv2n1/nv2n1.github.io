---

title: "aptitude-run-state-bundle(1)"
name: "aptitude-run-state-bundle"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aptitude-run-state-bundle/"
description: "aptitude-run-state-bundle – unpack an aptitude state bundle and invoke aptitude on it"
---

<p>aptitude-run-state-bundle – unpack an aptitude state bundle and invoke aptitude on it</p> <h2>SYNOPSIS</h2>
<pre><code>aptitude-run-state-bundle [&lt;options&gt;...] &lt;input-file&gt; [&lt;program&gt; [&lt;arguments&gt;...]]</code></pre><h2>DESCRIPTION</h2>
<p><br/>
<b>Note</b>
</p><p>This command is mostly for internal use and bug reporting in exceptional cases, it is not intended for end-users under normal circumstances.</p>
 <p><b>aptitude-run-state-bundle</b> unpacks the given aptitude state bundle created by <b><a href="/docs/linux/man/1-aptitude-create-state-bundle/">aptitude-create-state-bundle</a></b>(1) to a temporary directory, invokes &lt;<i>program</i>&gt; on it with the supplied &lt;<i>arguments</i>&gt;, and removes the temporary directory afterwards. If &lt;<i>program</i>&gt; is not supplied, it defaults to <b>aptitude</b>(8).</p> <h2>OPTIONS</h2>
<p>The following options may occur on the command-line before the input file. Options following the input file are presumed to be arguments to <b>aptitude</b>.</p>
<p><b>--append-args</b></p>
<p>Place the options that give the location of the state bundle at the end of the command line when invoking &lt;<i>program</i>&gt;, rather than at the beginning (the default is to place options at the beginning).</p>
<p><b>--help</b></p>
<p>Display a brief usage summary.</p>
<p><b>--prepend-args</b></p>
<p>Place the options that give the location of the state bundle at the beginning of the command line when invoking &lt;<i>program</i>&gt;, overriding any previous <b>--append-args</b> (the default is to place options at the beginning).</p>
<p><b>--no-clean</b></p>
<p>Do not remove the unpacked state directory after running <b>aptitude</b>. You might want to use this if, for instance, you are debugging a problem that appears when <b>aptitude</b>'s state file is modified. When <b>aptitude</b> finishes running, the name of the state directory will be printed so that you can access it in the future.</p><p>This option is enabled automatically by <b>--statedir</b>.</p> <p><b>--really-clean</b></p>
<p>Delete the state directory after running <b>aptitude</b>, even if <b>--no-clean</b> or <b>--statedir</b> was supplied.</p>
<p><b>--statedir</b></p>
<p>Instead of treating the input file as a state bundle, treat it as an unpacked state bundle. For instance, you can use this to access the state directory that was created by a prior run with <b>--no-clean</b>.</p>
<p><b>--unpack</b></p>
<p>Unpack the input file to a temporary directory, but don't actually run <b>aptitude</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-aptitude-create-state-bundle/">aptitude-create-state-bundle</a></b>(1), <b>aptitude</b>(8), <b><a href="/docs/linux/man/8-apt/">apt</a></b>(8)</p> <h2>AUTHORS</h2>
<p><b>Daniel Burrows</b> &lt;dburrows@debian.org&gt;</p>
<p>Main author of the document.</p>
<p><b>Manuel A. Fernandez Montecelo</b> &lt;mafm@debian.org&gt;</p>
<p>Main maintainer after Daniel Burrows, documentation about new features, corrections and formatting.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007 Daniel Burrows.</p>
<p>This manual page is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This manual page is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p>
