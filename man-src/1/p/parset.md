---
title: "parset(1)"
name: "parset"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parset/"
description: "parset – set shell variables in parallel"
---

<p>parset – set shell variables in parallel</p> <h2>SYNOPSIS</h2>
<p>parset variablename [options for GNU Parallel]</p><p>env_parset variablename [options for GNU Parallel]</p><h2>DESCRIPTION</h2>
<p><b>parset</b> is a shell function that puts the output from GNU <b>parallel</b> into shell variables.</p>
<p><b>env_parset</b> is a shell function that puts the output from <b>env_parallel</b> into shell variables.</p>
<p>The <b>parset</b> and <b>env_parset</b> functions are defined as part of <b>env_parallel</b>.</p>
<p>If <i>variablename</i> is a single variable name, this will be treated as the destination variable. If the variable is defined as an associative array (using <b>typeset -A myassoc</b>), this will be used. Otherwise the variable will be made into a normal array.</p>
<p>If <i>variablename</i> contains multiple names separated by ',' or space, the names will be the destination variables. The number of names must be at least the number of jobs.</p> <h2>OPTIONS</h2>
<p>Same as GNU <b>parallel</b>, but they are put <i>after</i> the destination variable.</p> <h2>SUPPORTED SHELLS</h2> <h3>Bash/Zsh/Ksh/Mksh</h3>
<p><i>Examples</i></p>
<p>Put output into <b>myarray</b>:</p>

<pre>  parset myarray seq 3 ::: 4 5 6
  echo &quot;${myarray[1]}&quot;
</pre>
<p>Put output into vars <b>$seq</b><b>, </b><b>$pwd</b><b>, </b><b>$ls</b><b></b>:</p>

<pre>  parset &quot;seq pwd ls&quot; ::: &quot;seq 10&quot; pwd ls
  echo &quot;$ls&quot;
</pre>
<p>Put output into vars <b>$seq</b><b>, </b><b>$pwd</b><b>, </b><b>$ls</b><b></b>:</p>

<pre>  into_vars=(seq pwd ls)
  parset &quot;${into_vars[*]}&quot; ::: &quot;seq 10&quot; pwd ls
  echo &quot;$ls&quot;
</pre>
<p>Put output into associative array <b>myassoc</b> (not supported for mksh):</p>

<pre>  typeset -A myassoc
  parset myassoc seq ::: 4 5 ::: 6 7
  echo &quot;${myassoc[4 7]}&quot;
</pre>
<p>The commands to run can be an array:</p>

<pre>  cmd=(&quot;echo first&quot; &quot;echo '&lt;&lt;joe  \&quot;double  space\&quot;  cartoon&gt;&gt;'&quot; &quot;pwd&quot;)
  parset data ::: &quot;${cmd[@]}&quot;
  echo &quot;${data[1]}&quot;
  echo &quot;${data[2]}&quot;
</pre>
<p><b>parset</b> can read from stdin (standard input) if it is a file:</p>

<pre>  parset res echo &lt; parallel_input_file
</pre>
<p>but <b>parset</b> can <i>not</i> be part of a pipe. In particular this means it cannot read from a pipe or write to a pipe:</p>

<pre>  seq 10 | parset res echo Does not work
</pre>
<p>but must instead use a tempfile:</p>

<pre>  seq 10 &gt; parallel_input
  parset res echo :::: parallel_input
  echo &quot;${res[1]}&quot;
  echo &quot;${res[9]}&quot;
</pre>
<p>or a FIFO:</p>

<pre>  mkfifo input_fifo
  seq 30 &gt; input_fifo &amp;
  parset res echo :::: input_fifo
  echo &quot;${res[1]}&quot;
  echo &quot;${res[29]}&quot;
</pre>
<p>or Bash/Zsh/Ksh process substitution:</p>

<pre>  parset res echo :::: &lt;(seq 100)
  echo &quot;${res[1]}&quot;
  echo &quot;${res[99]}&quot;
</pre>
<p><i>Installation</i></p>
<p>Put this in the relevant <b>$HOME</b><b>/.bashrc</b> or <b></b><b>$HOME</b><b>/.zshenv</b> or <b></b><b>$HOME</b><b>/.kshrc</b>:</p>

<pre>  . `which env_parallel.bash`
  . `which env_parallel.zsh`
  source `which env_parallel.ksh`
</pre>
<p>E.g. by doing:</p>

<pre>  echo '. `which env_parallel.bash`' &gt;&gt; $HOME/.bashrc
  echo '. `which env_parallel.zsh`' &gt;&gt; $HOME/.zshenv
  echo 'source `which env_parallel.ksh`' &gt;&gt; $HOME/.kshrc
</pre>
<p>or by doing:</p>

<pre>  env_parallel --install
</pre> <h3>ash/dash (FreeBSD's /bin/sh)</h3>
<p><i>Examples</i></p>
<p>ash does not support arrays.</p>
<p>Put output into vars <b>$seq</b><b>, </b><b>$pwd</b><b>, </b><b>$ls</b><b></b>:</p>

<pre>  parset &quot;seq pwd ls&quot; ::: &quot;seq 10&quot; pwd ls
  echo &quot;$ls&quot;
</pre>
<p><b>parset</b> can read from stdin (standard input) if it is a file:</p>

<pre>  parset res1,res2,res3 echo &lt; parallel_input_file
</pre>
<p>but <b>parset</b> can not be part of a pipe. In particular this means it cannot read from a pipe or write to a pipe:</p>

<pre>  seq 3 | parset res1,res2,res3 echo Does not work
</pre>
<p>but must instead use a tempfile:</p>

<pre>  seq 3 &gt; parallel_input
  parset res1,res2,res3 echo :::: parallel_input
  echo &quot;$res1&quot;
  echo &quot;$res2&quot;
  echo &quot;$res3&quot;
</pre>
<p>or a FIFO:</p>

<pre>  mkfifo input_fifo
  seq 3 &gt; input_fifo &amp;
  parset res1,res2,res3 echo :::: input_fifo
  echo &quot;$res1&quot;
  echo &quot;$res2&quot;
  echo &quot;$res3&quot;
</pre>
<p><i>Installation</i></p>
<p>Put the relevant one of these into <b>$HOME</b><b>/.profile</b>:</p>

<pre>  . `which env_parallel.sh`
  . `which env_parallel.ash`
  . `which env_parallel.dash`
</pre>
<p>E.g. by doing:</p>

<pre>  echo '. `which env_parallel.ash`' &gt;&gt; $HOME/.bashrc
</pre>
<p>or by doing:</p>

<pre>  env_parallel --install
</pre> <h2>EXIT STATUS</h2>
<p>Same as GNU <b>parallel</b>.</p> <h2>AUTHOR</h2>
<p>When using GNU <b>parallel</b> for a publication please cite:</p>
<p>O. Tange (2011): GNU Parallel - The Command-Line Power Tool, ;login: The USENIX Magazine, February 2011:42-47.</p>
<p>Copyright (C) 2007-10-18 Ole Tange, http://ole.tange.dk</p>
<p>Copyright (C) 2008-2010 Ole Tange, http://ole.tange.dk</p>
<p>Copyright (C) 2010-2024 Ole Tange, http://ole.tange.dk and Free Software Foundation, Inc.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or at your option any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p> <h3>Documentation license I</h3>
<p>Permission is granted to copy, distribute and/or modify this documentation under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the file LICENSES/GFDL-1.3-or-later.txt.</p> <h3>Documentation license II</h3>
<p>You are free:</p>
<dl> 
<dt><b>to Share</b></dt> 
<dd>to copy, distribute and transmit the work</dd> 
<dt><b>to Remix</b></dt> 
<dd>to adapt the work</dd>
</dl>
<p>Under the following conditions:</p>
<dl> 
<dt><b>Attribution</b></dt> 
<dd>You must attribute the work in the manner specified by the author or licensor (but not in any way that suggests that they endorse you or your use of the work).</dd> 
<dt><b>Share Alike</b></dt> 
<dd>If you alter, transform, or build upon this work, you may distribute the resulting work only under the same, similar or a compatible license.</dd>
</dl>
<p>With the understanding that:</p>
<dl> 
<dt><b>Waiver</b></dt> 
<dd>Any of the above conditions can be waived if you get permission from the copyright holder.</dd> 
<dt><b>Public Domain</b></dt> 
<dd>Where the work or any of its elements is in the public domain under applicable law, that status is in no way affected by the license.</dd> 
<dt><b>Other Rights</b></dt> 
<dd>In no way are any of the following rights affected by the license:</dd>
</dl> <ul> <li>Your fair dealing or fair use rights, or other applicable copyright exceptions and limitations;</li> <li>The author's moral rights;</li> <li>Rights other persons may have either in the work itself or in how the work is used, such as publicity or privacy rights.</li>
</ul> 
<dl> 
<dt><b>Notice</b></dt> 
<dd>For any reuse or distribution, you must make clear to others the license terms of this work.</dd>
</dl>
<p>A copy of the full license is included in the file as LICENCES/CC-BY-SA-4.0.txt</p> <h2>DEPENDENCIES</h2>
<p><b>parset</b> uses GNU <b>parallel</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-parallel/">parallel</a></b>(1), <b><a href="/docs/linux/man/1-env_parallel/">env_parallel</a></b>(1), <b><a href="/docs/linux/man/1-bash/">bash</a></b>(1).</p>
