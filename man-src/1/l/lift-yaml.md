---
title: "lift.yaml(1)"
name: "lift-yaml"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lift-yaml/"
description: "lift.yaml – Define a Lift test suite"
---

<p>lift.yaml – Define a Lift test suite</p> <h2>DESCRIPTION</h2>
<p>Lift provides an integration/functional test platform which handle <b>executable</b> tests easily and generically.</p>
<p><i>lift.yaml</i> files are used to define a test suite. Such a file is written in YAML ( &lt;http://yaml.org/&gt; ) and support 3 root sections types: <b>settings</b>, <b>local tests</b> and <b>remote tests</b>. These are documented further below in this documentation.</p>
<p>A Lift test suite is composed of at least one <i>lift.yaml</i> file but it is often a folder hierarchy with one <i>lift.yaml</i> file at each level.</p>
<p>Such a hierarchy is useful to define more specialized sub-suites (eg. one for basic functionalities, one for performances...). Each sub-suite has its own <i>lift.yaml</i> and can be run individually.</p>
<p>Settings defined on a <i>lift.yaml</i> file are inherited in sub-suites. Sub-suites can override inherited settings if they need to.</p> <h2>SETTINGS DEFINITION</h2>
<p>This section is used to define remotes machines that will be used for remote tests and to define environment variables that will be passed to tests.</p>
<p>Environment variables can be overridden for each test individually in their definition.</p>
<p>The 'settings' section has to be defined at the root of the <i>lift.yaml</i> file.</p> 
<pre>settings:
    # The 'define' keyword followed by the remote name
    define my_remote:
        host: localhost  # mandatory
        username: root  # mandatory
        password: foobar  # optional (if ssh keys are set properly)
    define my_other_remote:
        host: localhost
        username: not_root
        password: foobar
    # These will be transmitted to the test commands
    # They can be used as a way to pass common settings around
    environment:
        MY_ENV_VAR1: foo
        MY_ENV_VAR2: bar
</pre>
<h2>LOCAL TEST DEFINITION</h2>
<p>Each test is represented by a single section at the root of the <i>lift.yaml</i> file. Here is an example:</p> 
<pre># the 'test' keyword followed by the test name
test my_test_name:
    command: &quot;./my_test_executable --my-arg&quot;  # mandatory
    return code: 0  # optional (default to 0)
    timeout: 10  # optional, in seconds (no timeout by default)
    environment:  # optional
        MY_VAR: 42  # may override an already defined variable
</pre>
<p>If a test timeouts, it will return 124. You can therefore test that a command does timeout by setting the 'return code' value to 124.</p>
<p>The actual environment used by a test is computed in the following order: environment defined in higher level <i>lift.yaml</i> files (inheritance), then the environment defined in the current <i>lift.yaml</i> file and finally the environment defined in the test itself.</p>
<p>The 'command' can be an absolute path, a path relative to the current <i>lift.yaml</i> position or a system command (like ping, curl...)</p> <h2>REMOTE TEST DEFINITION</h2>
<p>Each remote test is represented by a single section at the root of the <i>lift.yaml</i> file. Please also refer to the local test definition documentation, as all options are reused in the same way for remote tests. Here is an example:</p> 
<pre># A known remote name followed by the 'test' keyword and the test name
# This defines a test that will be ran on my_remote.
my_remote test my_remote_test_name:
    command: &quot;sh test/test.sh --my-arg&quot;
    return code: 0
    timeout: 2
    # List files and folders that will be uploaded to the remote
    # before running the test.
    resources:
        - test/
    environment:
        MY_VAR: content
</pre>
<p>To be known, a remote has to be defined either in a higher level <i>lift.yaml</i> file (inheritance) or in the current <i>lift.yaml</i> or directly via the <b>--remote</b> option of the <b>lift</b> command line.</p>
<p>Files resources are uploaded &quot;flatly&quot; whereas folders keep their structure. Lift will take care of deleting all resources from the remote after the test is over.</p>
<p>The command will be executed in a temporary directory that will be created on the remote. Resources will be put in this directory, so you can use relative paths to them in your command/executable.</p> <h2>FULL TEST SUITE EXAMPLE</h2>
<p>The <i>example</i> folder at the root of the Lift sources contains a fully commented example of a Lift test suite, which can also be used as a functional test suite for Lift itself.</p>
<p>On Debian systems, the <i>example</i> folder can be found in <i>/usr/share/doc/lift/example</i>.</p> <h2>SEE ALSO</h2>
<p>For the command line utility, see <b>lift</b> (1)</p> <h2>AUTHOR</h2>
<p>Written an maintained by Nicolas Delvaux &lt;contact@nicolas-delvaux.org&gt;</p> <h2>COPYRIGHT</h2>
<p>GPL2+</p>
