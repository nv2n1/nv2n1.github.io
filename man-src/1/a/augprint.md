---
title: "augprint(1)"
name: "augprint"
section: "1"
letter: "a"
url: "/docs/linux/man/1-augprint/"
description: "augprint – create an idempotent augtool script for a given file"
---

<p>augprint – create an idempotent augtool script for a given file</p> <h2>SYNOPSIS</h2>
<pre><code>augprint [--pretty|-p] [--regexp[=n]|-r[n]] [--noseq|-s] [--verbose|-v] [--lens name|-l name] [--target /target|-t /target] FILE</code></pre><h2>DESCRIPTION</h2>
<p><b>augprint</b> creates an augtool script for a given <b>FILE</b> consisting primarily of &quot;set&quot; commands.</p>
<p>The resulting augtool script is designed to be idempotent, and will not result in any changes when applied to the original file.</p>
<p><b>augprint</b> replaces each numbered location in the tree with a path-expression that uniquely identifies the position using the values <i>within</i> that position.</p>
<p>This makes the path-expression independant of the position-number, and thereby applicable to files which in which the same data may exist at an alternate position-number</p>
<p>See &quot;Examples&quot; for sample output</p> <h3>Regexp output</h3>
<p>By default <b>augprint</b> produces path-expressions made up of simple equality &quot;=&quot; comparisions</p>

<pre>  set /files/etc/hosts/seq::*[ipaddr='127.0.0.1']/ipaddr '127.0.0.1'
</pre>
<p>The option <b>--regexp</b> changes the output to produce regular expression comparisions</p>

<pre>  set /files/etc/hosts/seq::*[ipaddr=~regexp('127\\.0\\..*')]/ipaddr '127.0.0.1'
</pre>
<p>The minimum length <i>N</i> of the regular expression can be specified using &quot;--regexp=N&quot;</p>
<p><b>augprint</b> will choose a longer regular expression than <i>N</i> if multiple values would match using the <i>N</i> character regular expression.</p> <h3>Limitations</h3>
<p><i>Append-only</i></p>
<p>The output is based primarily on set operations. The set operation can only:</p>
<p>a) change an existing value in-situ</p>
<p>b) append a new value after the last position in the group</p>
<p>This means that when an entry is re-created, it may not be in the same position as originally intended. ie if the entry for 192.0.2.3 does not already exist, it will be created as the <i>last</i> entry in <i>/etc/hosts</i></p>
<p>Often, such out-of-sequence entries will not matter to the resulting configuration file. If it does matter, further manual editing of the &quot;augtool&quot; script will be required.</p>
<p><i>Repeated Values</i></p>
<p><b>augprint</b> is not always successful in finding a path-expression which is unique to a position. In this case <b>augprint</b> appends a position to an expression which is not unique</p>
<p>This occurs in particular if there are repeated values within the file.</p>
<p>For an <i>/etc/hosts</i> file of</p>

<pre>  #------
  192.0.2.3   defaultdns
  #------
</pre>
<p><b>augprint</b> would produce the output</p>

<pre>  set /files/etc/hosts/#comment[.='--------'][1] '--------'
  set /files/etc/hosts/seq::*[ipaddr='192.0.2.3']/ipaddr '192.0.2.3'
  set /files/etc/hosts/seq::*[ipaddr='192.0.2.3']/canonical 'defaultdns'
  set /files/etc/hosts/#comment[.='--------'][2] '--------'
</pre>
<p>Notice how &quot;#comment&quot; paths have &quot;[1]&quot; and &quot;[2]&quot; appended respectively to the &quot;[expr]&quot;</p>
<p>Other paths which do have unique path-expressions are not directly affected</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Include the original numbered paths as comments in the output</dd> 
<dt><b>-p</b>, <b>--pretty</b></dt> 
<dd>Create more readable output by adding spaces and empty lines</dd> 
<dt><b>-r</b>, <b>-r</b><i>N</i>, <b>--regexp</b>, <b>--regexp</b>=<i>N</i></dt> 
<dd>Generate regular expressions to match values, using a minumum length of <i>N</i> characters from the value <p><i>N</i> can be omitted and defaults to 8</p> </dd> 
<dt><b>-l</b>, <b>--lens</b>=<i>LENS</i></dt> 
<dd>Use <i>LENS</i> for the given file; without this option, <b>augprint</b> uses the default lens for the file</dd> 
<dt><b>-t</b> <i>targetfile</i>, <b>--target</b>=<i>targetfile</i></dt> 
<dd>Generate the script for the <i>FILE</i> specified as if its path was really <i>targetfile</i> <p>This will apply the lens corresponding to <i>targetfile</i> to <i>FILE</i> and modifying the resulting path-expressions of <i>FILE</i> to correspond to <i>targetfile</i></p> <p><i>targetfile</i> must be the full path name, starting with a '/'</p> <p>See &quot;Examples&quot; for how <b>--target</b> can be used in practice</p> </dd> 
<dt><b>-s</b>, <b>--noseq</b></dt> 
<dd>Do not use &quot;seq::*&quot; in the output, use &quot;*&quot; instead. For example  <pre>  set /files/etc/hosts/*[ipaddr='127.0.0.1']/ipaddr '127.0.0.1'
    </pre> <p>IMPORTANT: The resulting output will no longer <i>create</i> a new entry for 127.0.0.1 if none already exists. The &quot;--noseq&quot; option exists so that the resulting paths can be used with augeas versions prior to 1.13.0 (subject to this limitation)</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>These examples use the following <i>/etc/hosts</i> file as the <i>FILE</i></p>

<pre>  127.0.0.1   localhost localhost.localdomain localhost4 localhost4.localdomain4
  192.0.2.3   dns-a
  192.0.2.4   dns-b
</pre>
<p>The output from &quot;augtool 'print /files/etc/hosts'&quot; would be</p>

<pre>  /files/etc/hosts
  /files/etc/hosts/1
  /files/etc/hosts/1/ipaddr = &quot;127.0.0.1&quot;
  /files/etc/hosts/1/canonical = &quot;localhost&quot;
  /files/etc/hosts/1/alias[1] = &quot;localhost.localdomain&quot;
  /files/etc/hosts/1/alias[2] = &quot;localhost4&quot;
  /files/etc/hosts/1/alias[3] = &quot;localhost4.localdomain4&quot;
  /files/etc/hosts/2
  /files/etc/hosts/2/ipaddr = &quot;192.0.2.3&quot;
  /files/etc/hosts/2/canonical = &quot;dns-a&quot;
  /files/etc/hosts/3
  /files/etc/hosts/3/ipaddr = &quot;192.0.2.4&quot;
  /files/etc/hosts/3/canonical = &quot;dns-b&quot;
</pre> <h3>Default output</h3>
<p>&quot;augprint /etc/hosts&quot;</p>

<pre>  set /files/etc/hosts/seq::*[ipaddr='127.0.0.1']/ipaddr '127.0.0.1'
  set /files/etc/hosts/seq::*[ipaddr='127.0.0.1']/canonical 'localhost'
  set /files/etc/hosts/seq::*[ipaddr='127.0.0.1']/alias[.='localhost.localdomain'] 'localhost.localdomain'
  set /files/etc/hosts/seq::*[ipaddr='127.0.0.1']/alias[.='localhost4'] 'localhost4'
  set /files/etc/hosts/seq::*[ipaddr='127.0.0.1']/alias[.='localhost4.localdomain4'] 'localhost4.localdomain4'
  set /files/etc/hosts/seq::*[ipaddr='192.0.2.3']/ipaddr '192.0.2.3'
  set /files/etc/hosts/seq::*[ipaddr='192.0.2.3']/canonical 'dns-a'
  set /files/etc/hosts/seq::*[ipaddr='192.0.2.4']/ipaddr '192.0.2.4'
  set /files/etc/hosts/seq::*[ipaddr='192.0.2.4']/canonical 'dns-b'
</pre> <h3>Verbose output</h3>
<p>&quot;augprint --verbose /etc/hosts&quot;</p>

<pre>  #   /files/etc/hosts
  #   /files/etc/hosts/1
  #   /files/etc/hosts/1/ipaddr  '127.0.0.1'
  set /files/etc/hosts/seq::*[ipaddr='127.0.0.1']/ipaddr '127.0.0.1'
  #   /files/etc/hosts/1/canonical  'localhost'
  set /files/etc/hosts/seq::*[ipaddr='127.0.0.1']/canonical 'localhost'
  #   /files/etc/hosts/1/alias[1]  'localhost.localdomain'
  set /files/etc/hosts/seq::*[ipaddr='127.0.0.1']/alias[.='localhost.localdomain'] 'localhost.localdomain'
  ...
</pre> <h3>Rexexp output</h3>
<p>&quot;augprint --regexp=4 /etc/hosts&quot;</p>

<pre>  set /files/etc/hosts/seq::*[ipaddr=~regexp('127\\..*')]/ipaddr '127.0.0.1'
  set /files/etc/hosts/seq::*[ipaddr=~regexp('127\\..*')]/canonical 'localhost'
  set /files/etc/hosts/seq::*[ipaddr=~regexp('127\\..*')]/alias[.=~regexp('localhost\\..*')] 'localhost.localdomain'
  set /files/etc/hosts/seq::*[ipaddr=~regexp('127\\..*')]/alias[.=~regexp('localhost4')] 'localhost4'
  set /files/etc/hosts/seq::*[ipaddr=~regexp('127\\..*')]/alias[.=~regexp('localhost4\\..*')] 'localhost4.localdomain4'
  set /files/etc/hosts/seq::*[ipaddr=~regexp('192\\.0\\.2\\.3')]/ipaddr '192.0.2.3'
  set /files/etc/hosts/seq::*[ipaddr=~regexp('192\\.0\\.2\\.3')]/canonical 'dns-a'
  set /files/etc/hosts/seq::*[ipaddr=~regexp('192\\.0\\.2\\.4')]/ipaddr '192.0.2.4'
  set /files/etc/hosts/seq::*[ipaddr=~regexp('192\\.0\\.2\\.4')]/canonical 'dns-b'
</pre>
<p>Note that although a <i>minimum</i> length of 4 has been specified, <b>augprint</b> will choose longer regular expressions as needed to ensure a unique match.</p> <h3>Using --lens</h3>
<p>If a file is not assocatiated with a lens by default, <i>--lens lensname</i> can be used to specify a lens.</p>
<p>When <i>--lens</i> is specified, the output is prefixed with suitable &quot;transform&quot; and &quot;load-file&quot; statements, as required to complete the augtool script, and a <i>setm</i> statement to exclude other autoloaded lenses.</p>
<p>&quot;augprint --lens shellvars /etc/skel/.bashrc&quot;</p>

<pre>  setm /augeas/load/*[incl='/etc/skel/.bashrc' and label() != 'shellvars']/excl '/etc/skel/.bashrc'
  transform shellvars incl /etc/skel/.bashrc
  load-file /etc/skel/.bashrc
  set /files/etc/skel/.bashrc/#comment[.='.bashrc'] '.bashrc'
  set /files/etc/skel/.bashrc/#comment[.='Source global definitions'] 'Source global definitions'
  set /files/etc/skel/.bashrc/@if[.='[ -f /etc/bashrc ]'] '[ -f /etc/bashrc ]'
  set /files/etc/skel/.bashrc/@if[.='[ -f /etc/bashrc ]']/.source '/etc/bashrc'
  set /files/etc/skel/.bashrc/#comment[.='User specific environment'] 'User specific environment'
  ...
</pre>
<p>The lenses &quot;simplelines&quot; &quot;shellvars&quot; are most commonly useful as lenses for files that do not have a specific lens</p> <h3>Using --target</h3>
<p>In order to prepare an augtool script intended for a given file, it may be desired to copy the file to another location, rather than editting the original file.</p>
<p>The option <i>--target</i> simplifies this process.</p>
<p>a) copy <i>/etc/hosts</i> to a new location</p>

<pre>   cp /etc/hosts ~
</pre>
<p>b) edit <i>~/hosts</i> to suit</p>

<pre>   echo '192.0.2.7   defaultdns' &gt;&gt; ~/hosts
</pre>
<p>c) Run &quot;augprint&quot; as follows</p>

<pre>   augprint --target /etc/hosts ~/hosts
</pre>
<p>d) Copy the relevant part of the output to an augtool script or other Augeas client</p>

<pre>   set /files/etc/hosts/seq::*[ipaddr='192.0.2.7']/ipaddr '192.0.2.7'
   set /files/etc/hosts/seq::*[ipaddr='192.0.2.7']/canonical 'defaultdns'
</pre>
<p>Notice that &quot;augprint&quot; has generated paths corresponding to <i>--target</i> (/etc/hosts) instead of the <i>FILE</i> argument (~/hosts)</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>AUGEAS_ROOT</b></dt> 
<dd>The effective file system root, defaults to '/'.</dd> 
<dt><b>AUGEAS_LENS_LIB</b></dt> 
<dd>Colon separated list of directories with lenses. Directories specified here are searched before the default directories <i>/usr/share/augeas/lenses</i> and <i>/usr/share/augeas/lenses/dist</i></dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status is 0 when the command was successful and 1 if any error occurred.</p> <h2>FILES</h2>
<p>Lenses and schema definitions in <i>/usr/share/augeas/lenses</i> and <i>/usr/share/augeas/lenses/dist</i></p> <h2>AUTHOR</h2>
<p>George Hansper &lt;george@hansper.id.au&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2022 George Hansper</p>
<p>Augeas (and augprint) are distributed under the GNU Lesser General Public License (LGPL), version 2.1</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-augtool/">augtool</a></b>(1)</p>
<p><b>Augeas</b> project homepage &lt;https://www.augeas.net/&gt;</p>
<p><b>Augeas</b> path expressions &lt;https://github.com/hercules-team/augeas/wiki/Path-expressions&gt;</p>
