---
title: "dh_octave_check(1)"
name: "dh_octave_check"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_octave_check/"
description: "dh_octave_check – automatically run an Octave add-on package test suite"
---

<p>dh_octave_check – automatically run an Octave add-on package test suite</p> <h2>SYNOPSIS</h2>
<pre><code>dh_octave_check</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_octave_check</b> performs the automated tests present in both <i>*.m</i> and C++ files in the sub-directories of the current directory, which should be the top-level source directory of an Octave add-on package. It also runs the script <i>debian/check.m</i>, if it exists.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>Some aspects of the execution of <b>dh_octave_check</b> can be controlled through the environment variables listed below. These variables can be set via either the &quot;export&quot; directive in &quot;debian/rules&quot; or the &quot;debian/checkvars&quot; file, using the shell syntax &quot;VARIABLE=value&quot;. The latter file is sourced by <b>dh_octave_check</b>.</p>
<dl> 
<dt>DH_OCTAVE_EXCLUDE_TEST</dt> 
<dd>A space-separated list with the the names of the files whose unit tests should not be run.</dd> 
<dt>DH_OCTAVE_TEST_OPT</dt> 
<dd>The optional second argument for Octave’s test function. Allowed values are &quot;quiet&quot;, &quot;normal&quot;, and &quot;verbose&quot;.</dd> 
<dt>DH_OCTAVE_TEST_ENV</dt> 
<dd>Prefix for calling the Octave command. It can be used for setting environment variables to Sensible values (for instance &quot;LD_PRELOAD=&quot;) and specifying another program under which Octave must be run (like &quot;xvfb-run&quot;).</dd> 
<dt>octave</dt> 
<dd>Name of the Octave binary to run (defaults to &quot;octave-cli&quot;).</dd> 
<dt>octave_options</dt> 
<dd>Command line options for Octave (defaults to &quot;--no-history --silent --no-init-file --no-window-system&quot;).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7), <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1), <b>dh_octave_substvar</b>(1), <b>dh_octave_clean</b>(1), <b>dh_octave_version</b>(1), <b>dh_octave_changelogs</b>(1), <b>dh_octave_examples</b>(1)</p>
<p>This program is meant to be used together with debhelper for Debian packages derived from Octave add-on packages. It is recommended to enable it by adding the dh-sequence-octave virtual package to Build-Depends, Build-Depends-Arch or Build-Depends-Indep. This is equivalent to adding dh-octave to the same field and adding --with=octave to the dh sequencer in debian/rules, except that only -arch/-indep/profiled builds are affected. This is also slightly more simple in the most common case.</p> <h2>AUTHOR</h2>
<p>Rafael Laboissière &lt;rafael@debian.org&gt;</p>
