---
title: "kyua.conf(5)"
name: "kyua-conf"
section: "5"
letter: "k"
url: "/docs/linux/man/5-kyua-conf/"
description: "kyua.conf – Configuration file for the kyua tool"
---

<p><code>kyua.conf</code> – Configuration file for the kyua tool</p> <h2>SYNOPSIS</h2>
<pre><code>syntax(int version);</code></pre><p>Variables: architecture, platform, test_suites, unprivileged_user.</p><h2>DESCRIPTION</h2>
<p>The configuration of Kyua is a simple collection of key/value pairs called configuration variables. There are configuration variables that have a special meaning to the runtime engine implemented by kyua(1), and there are variables that only have meaning in the context of particular test suites.</p>
<p>Configuration files are Lua scripts. In their most basic form, their whole purpose is to assign values to variables, but the user has the freedom to implement any logic he desires to compute such values.</p> <h3>File versioning</h3>
<p>Every <code>kyua.conf</code> file starts with a call to <code>syntax</code>(<var>int version</var>). This call determines the specific schema used by the file so that future backwards-incompatible modifications to the file can be introduced.</p>
<p>Any new <code>kyua.conf</code> file should set <var>version</var> to ‘2’.</p> <h3>Runtime configuration variables</h3>
<p>The following variables are internally recognized by kyua(1):</p> <dl> 
<dt><var>architecture</var></dt> 
<dd>Name of the system architecture (aka processor type).</dd> 
<dt><var>parallelism</var></dt> 
<dd>Maximum number of test cases to execute concurrently.</dd> 
<dt><var>platform</var></dt> 
<dd>Name of the system platform (aka machine type).</dd> 
<dt><var>unprivileged_user</var></dt> 
<dd>Name or UID of the unprivileged user. <p>If set, the given user must exist in the system and his privileges will be used to run test cases that need regular privileges when kyua(1) is executed as root.</p> </dd>
</dl> <h3>Test-suite configuration variables</h3>
<p>Each test suite is able to recognize arbitrary configuration variables, and their type and meaning is specific to the test suite. Because the existence and naming of these variables depends on every test suite, this manual page cannot detail them; please refer to the documentation of the test suite you are working with for more details on this topic.</p>
<p>Test-suite specific configuration variables are defined inside the <var>test_suites</var> dictionary. The general syntax is:</p> <pre>test_suites.&lt;test_suite_name&gt;.&lt;variable_name&gt; = &lt;value&gt;</pre> <p>where <var>test_suite_name</var> is the name of the test suite, <var>variable_name</var> is the name of the variable to set, and <var>value</var> is a value. The value can be a string, an integer or a boolean.</p> <h2>FILES</h2>
<dl> 
<dt>/usr/share/kyua/examples/kyua.conf</dt> 
<dd>Sample configuration file.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following <code>kyua.conf</code> shows a simple configuration file that overrides a bunch of the built-in kyua(1) configuration variables:</p> <pre>syntax(2)

architecture = 'x86_64'
platform = 'amd64'</pre> <p>The following is a more complex example that introduces the definition of per-test suite configuration variables:</p> <pre>syntax(2)

-- Assign built-in variables.
unprivileged_user = '_tests'

-- Assign test-suite variables.  All of these must be strings.
test_suites.NetBSD.file_systems = 'ffs ext2fs'
test_suites.X11.graphics_driver = 'vesa'</pre> <h2>SEE ALSO</h2>
<p>kyua(1)</p>
