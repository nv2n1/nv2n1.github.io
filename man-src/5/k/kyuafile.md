---
title: "kyuafile(5)"
name: "kyuafile"
section: "5"
letter: "k"
url: "/docs/linux/man/5-kyuafile/"
description: "Kyuafile – Test suite description files"
---

<p><code>Kyuafile</code> – Test suite description files</p> <h2>SYNOPSIS</h2>
<pre><code>atf_test_program(string name, [string metadata]);
current_kyuafile();
fs.basename(string path);
fs.dirname(string path);
fs.exists(string path);
fs.files(string path);
fs.is_absolute(string path);
fs.join(string path, string path);
include(string path);
plain_test_program(string name, [string metadata]);
syntax(int version);
tap_test_program(string name, [string metadata]);
test_suite(string name);</code></pre><h2>DESCRIPTION</h2>
<p>A test suite is a collection of test programs and is represented by a hierarchical layout of test binaries on the file system. Any subtree of the file system can represent a test suite, provided that it includes one or more <code>Kyuafile</code>s, which are the test suite definition files.</p>
<p>A <code>Kyuafile</code> is a Lua script whose purpose is to describe the structure of the test suite it belongs to. To do so, the script has access to a collection of special functions provided by kyua(1) as described in Helper functions.</p> <h3>File versioning</h3>
<p>Every <code>Kyuafile</code> file starts with a call to <code>syntax</code>(<var>int version</var>). This call determines the specific schema used by the file so that future backwards-incompatible modifications to the file can be introduced.</p>
<p>Any new <code>Kyuafile</code> file should set <var>version</var> to ‘2’.</p> <h3>Test suite definition</h3>
<p>If the <code>Kyuafile</code> registers any test programs, the <code>Kyuafile</code> must define the name of the test suite the test programs belong to by using the <code>test_suite</code>() function at the very beginning of the file.</p>
<p>The test suite name provided in the <code>test_suite</code>() call tells kyua(1) which set of configuration variables from kyua.conf(5) to pass to the test programs at run time.</p> <h3>Test program registration</h3>
<p>A <code>Kyuafile</code> can register test programs by means of a variety of <code>*_test_program</code>() functions, all of which take the name of a test program and a set of optional metadata properties that describe such test program.</p>
<p>The test programs to be registered must live in the current directory; in other words, the various <code>*_test_program</code>() calls cannot reference test programs in other directories. The rationale for this is to force all <code>Kyuafile</code> files to be self-contained, and to simplify their internal representation.</p>
<p><i>ATF test programs</i> are those that use the atf(7) libraries. They can be registered with the <code>atf_test_program</code>() table constructor. This function takes the <var>name</var> of the test program and a collection of optional metadata settings for all the test cases in the test program. Any metadata properties defined by the test cases themselves override the metadata values defined here.</p>
<p><i>Plain test programs</i> are those that return 0 on success and non-0 on failure; in general, most test programs (even those that use fancy unit-testing libraries) behave this way and thus also qualify as plain test programs. They can be registered with the <code>plain_test_program</code>() table constructor. This function takes the <var>name</var> of the test program, an optional <var>test_suite</var> name that overrides the global test suite name, and a collection of optional metadata settings for the test program.</p>
<p><i>TAP test programs</i> are those that implement the Test Anything Protocol. They can be registered with the <code>tap_test_program</code>() table constructor. This function takes the <var>name</var> of the test program and a collection of optional metadata settings for the test program.</p>
<p>The following metadata properties can be passed to any test program definition:</p> <dl> 
<dt><var>allowed_architectures</var></dt> 
<dd>Whitespace-separated list of machine architecture names allowed by the test. If empty or not defined, the test is allowed to run on any machine architecture.</dd> 
<dt><var>allowed_platforms</var></dt> 
<dd>Whitespace-separated list of machine platform names allowed by the test. If empty or not defined, the test is allowed to run on any machine platform.</dd> 
<dt><var>custom.NAME</var></dt> 
<dd>Custom variable defined by the test where ‘NAME’ denotes the name of the variable. These variables are useful to tag your tests with information specific to your project. The values of such variables are propagated all the way from the tests to the results files and later to any generated reports. <p>Note that if the name happens to have dashes or any other special characters in it, you will have to use a special Lua syntax to define the property. Refer to the EXAMPLES section below for clarification.</p> </dd> 
<dt><var>description</var></dt> 
<dd>Textual description of the test.</dd> 
<dt><var>is_exclusive</var></dt> 
<dd>If true, indicates that this test program cannot be executed along any other programs at the same time. Test programs that affect global system state, such as those that modify the value of a <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) setting, must set themselves as exclusive to prevent failures due to race conditions. Defaults to false.</dd> 
<dt><var>required_configs</var></dt> 
<dd>Whitespace-separated list of configuration variables that the test requires to be defined before it can run.</dd> 
<dt><var>required_disk_space</var></dt> 
<dd>Amount of available disk space that the test needs to run successfully.</dd> 
<dt><var>required_files</var></dt> 
<dd>Whitespace-separated list of paths that the test requires to exist before it can run.</dd> 
<dt><var>required_memory</var></dt> 
<dd>Amount of physical memory that the test needs to run successfully.</dd> 
<dt><var>required_programs</var></dt> 
<dd>Whitespace-separated list of basenames or absolute paths pointing to executable binaries that the test requires to exist before it can run.</dd> 
<dt><var>required_user</var></dt> 
<dd>If empty, the test has no restrictions on the calling user for it to run. If set to ‘unprivileged’, the test needs to not run as root. If set to ‘root’, the test must run as root.</dd> 
<dt><var>timeout</var></dt> 
<dd>Amount of seconds that the test is allowed to execute before being killed.</dd>
</dl> <h3>Recursion</h3>
<p>To reference test programs in another subdirectory, a different <code>Kyuafile</code> must be created in that directory and it must be included into the original <code>Kyuafile</code> by means of the <code>include</code>() function.</p>
<p><code>include</code>() may only be called with a relative path and with at most one directory component. This is by design: Kyua uses the file system structure as the layout of the test suite definition. Therefore, each subdirectory in a test suite must include its own <code>Kyuafile</code> and each <code>Kyuafile</code> can only descend into the <code>Kyuafile</code>s of immediate subdirectories.</p>
<p>If you need to source a <code>Kyuafile</code> located in disjoint parts of your file system namespace, you will have to create a ‘shadow tree’ using symbolic links and possibly helper <code>Kyuafile</code>s to plug the various subdirectories together. See the EXAMPLES section below for details.</p>
<p>Note that each file is processed in its own Lua environment: there is no mechanism to pass state from one file to the other. The reason for this is that there is no such thing as a “top-level” <code>Kyuafile</code> in a test suite: the user has to be able to run the test suite from any directory in a given hierarchy, and this execution must not depend on files that live in parent directories.</p> <h3>Top-level Kyuafile</h3>
<p>Every system has a top directory into which test suites get installed. The default is /usr/tests. Within this directory live test suites, each of which is in an independent subdirectory. Each subdirectory can be provided separately by independent third-party packages.</p>
<p>Kyua allows running all the installed test suites at once in order to provide comprehensive cross-component reports. In order to do this, there is a special file in the top directory that knows how to inspect the subdirectories in search for other Kyuafiles and include them.</p>
<p>The FILES section includes more details on where this file lives.</p> <h3>Helper functions</h3>
<p>The ‘base’, ‘string’, and ‘table’ Lua modules are fully available in the context of a <code>Kyuafile</code>.</p>
<p>The following extra functions are provided by Kyua:</p> <dl> 
<dt><var>string</var> <code>current_kyuafile</code>()</dt> 
<dd>Returns the absolute path to the current <code>Kyuafile</code>.</dd> 
<dt><var>string</var> <code>fs.basename</code>(<var>string path</var>)</dt> 
<dd>Returns the last component of the given path.</dd> 
<dt><var>string</var> <code>fs.dirname</code>(<var>string path</var>)</dt> 
<dd>Returns the given path without its last component or a dot if the path has a single component.</dd> 
<dt><var>bool</var> <code>fs.exists</code>(<var>string path</var>)</dt> 
<dd>Checks if the given path exists. If the path is not absolute, it is relative to the directory containing the <code>Kyuafile</code> in which the call to this function occurs.</dd> 
<dt><var>iterator</var> <code>fs.files</code>(<var>string path</var>)</dt> 
<dd>Opens a directory for scanning of its entries. The returned iterator yields an entry on each call, and the entry is simply the filename. If the path is not absolute, it is relative to the directory containing the <code>Kyuafile</code> in which the call to this function occurs.</dd> 
<dt><var>is_absolute</var> <code>fs.is_absolute</code>(<var>string path</var>)</dt> 
<dd>Returns true if the given path is absolute; false otherwise.</dd> 
<dt><var>join</var> <code>fs.join</code>(<var>string path</var>, <var>string path</var>)</dt> 
<dd>Concatenates the two paths. The second path cannot be absolute.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/usr/tests/Kyuafile.</dt> 
<dd>Top-level <code>Kyuafile</code> for the current system.</dd> 
<dt>/usr/share/kyua/examples/Kyuafile.top.</dt> 
<dd>Sample file to serve as a top-level <code>Kyuafile</code>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following <code>Kyuafile</code> is the simplest you can define. It provides a test suite definition and registers a couple of different test programs using different interfaces:</p> <pre>syntax(2)

test_suite('first')

atf_test_program{name='integration_test'}
plain_test_program{name='legacy_test'}</pre> <p>The following example is a bit more elaborate. It introduces some metadata properties to the test program definitions and recurses into a couple of subdirectories:</p> <pre>syntax(2)

test_suite('second')

plain_test_program{name='legacy_test',
                   allowed_architectures='amd64 i386',
                   required_files='/bin/ls',
                   timeout=30}

tap_test_program{name='privileged_test',
                 required_user='root'}

include('module-1/Kyuafile')
include('module-2/Kyuafile')</pre> <p>The syntax to define custom properties may be not obvious if their names have any characters that make the property name not be a valid Lua identifier. Dashes are just one example. To set such properties, do something like this:</p> <pre>syntax(2)

test_suite('FreeBSD')

plain_test_program{name='the_test',
                   ['custom.FreeBSD-Bug-Id']='category/12345'}</pre> <h3>Connecting disjoint test suites</h3>
<p>Now suppose you had various test suites on your file system and you would like to connect them together so that they could be executed and treated as a single unit. The test suites we would like to connect live under /usr/tests, /usr/local/tests and ~/local/tests.</p>
<p>We cannot create a <code>Kyuafile</code> that references these because the <code>include</code>() directive does not support absolute paths. Instead, what we can do is create a shadow tree using symbolic links:</p> <pre>$ mkdir ~/everything
$ ln -s /usr/tests ~/everything/system-tests
$ ln -s /usr/local/tests ~/everything/local-tests
$ ln -s ~/local/tests ~/everything/home-tests</pre> <p>And then we create an ~/everything/Kyuafile file to drive the execution of the integrated test suite:</p> <pre>syntax(2)

test_suite('test-all-the-things')

include('system-tests/Kyuafile')
include('local-tests/Kyuafile')
include('home-tests/Kyuafile')</pre> <p>Or, simply, you could reuse the sample top-level <code>Kyuafile</code> to avoid having to manually craft the list of directories into which to recurse:</p> <pre>$ cp /usr/share/kyua/examples/Kyuafile.top ~/everything/Kyuafile</pre> <h2>SEE ALSO</h2>
<p>kyua(1)</p>
