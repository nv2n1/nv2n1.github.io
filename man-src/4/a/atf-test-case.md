---
title: "atf-test-case(4)"
name: "atf-test-case"
section: "4"
letter: "a"
url: "/docs/linux/man/4-atf-test-case/"
description: "atf-test-case – generic description of test cases"
---

<p><code>atf-test-case</code> – generic description of test cases</p> <h2>DESCRIPTION</h2>
<p>A <i>test case</i> is a piece of code that stress-tests a specific feature of the software. This feature is typically self-contained enough, either in the amount of code that implements it or in the general idea that describes it, to warrant its independent testing. Given this, test cases are very fine-grained, but they attempt to group similar smaller tests which are semantically related.</p>
<p>A test case is defined by three components regardless of the language it is implemented in: a header, a body and a cleanup routine. The <i>header</i> is, basically, a declarative piece of code that defines several properties to describe what the test case does and how it behaves. In other words: it defines the test case's <i>meta-data</i>, further described in the Meta-data section. The <i>body</i> is the test case itself. It executes all actions needed to reproduce the test, and checks for failures. This body is only executed if the abstract conditions specified by the header are met. The <i>cleanup</i> routine is a piece of code always executed after the body, regardless of the exit status of the test case. It can be used to undo side-effects of the test case. Note that almost all side-effects of a test case are automatically cleaned up by the library; this is explained in more detail in the rest of this document.</p>
<p>It is extremely important to keep the separation between a test case's header and body well-defined, because the header is <i>always</i> parsed, whereas the body is only executed when the conditions defined in the header are met and when the user specifies that test case.</p>
<p>At last, test cases are always contained into test programs. The test programs act as a front-end to them, providing a consistent interface to the user and several APIs to ease their implementation.</p> <h3>Results</h3>
<p>Upon termination, a test case reports a status and, optionally, a textual reason describing why the test reported such status. The caller must ensure that the test case really performed the task that its status describes, as the test program may be bogus and therefore providing a misleading result, e.g., providing a result that indicates success but the error code of the program says otherwise.</p>
<p>The possible exit status of a test case are one of the following:</p>
<dl> 
<dt>expected_death</dt> 
<dd>The test case expects to terminate abruptly.</dd> 
<dt>expected_exit</dt> 
<dd>The test case expects to exit cleanly.</dd> 
<dt>expected_failure</dt> 
<dd>The test case expects to exit with a controller fatal/non-fatal failure. If this happens, the test program exits with a success error code.</dd> 
<dt>expected_signal</dt> 
<dd>The test case expects to receive a signal that makes it terminate.</dd> 
<dt>expected_timeout</dt> 
<dd>The test case expects to execute for longer than its timeout.</dd> 
<dt>passed</dt> 
<dd>The test case was executed successfully. The test program exits with a success error code.</dd> 
<dt>skipped</dt> 
<dd>The test case could not be executed because some preconditions were not met. This is not a failure because it can typically be resolved by adjusting the system to meet the necessary conditions. This is always accompanied by a <i>reason</i>, a message describing why the test was skipped. The test program exits with a success error code.</dd> 
<dt>failed</dt> 
<dd>An error appeared during the execution of the test case. This is always accompanied by a <i>reason</i>, a message describing why the test failed. The test program exits with a failure error code.</dd>
</dl>
<p>The usefulness of the ‘expected_*’ results comes when writing test cases that verify known failures caused, in general, due to programming errors (aka bugs). Whenever the faulty condition that the ‘expected_*’ result is trying to cover is fixed, then the test case will be reported as ‘failed’ and the developer will have to adjust it to match its new condition.</p>
<p>It is important to note that all ‘expected_*’ results are only provided as a <i>hint</i> to the caller; the caller must verify that the test case did actually terminate as the expected condition says.</p> <h3>Input/output</h3>
<p>Test cases are free to print whatever they want to their stdout(4) and stderr(4) file descriptors. They are, in fact, encouraged to print status information as they execute to keep the user informed of their actions. This is specially important for long test cases.</p>
<p>Test cases will log their results to an auxiliary file, which is then collected by the test program they are contained in. The developer need not care about this as long as he uses the correct APIs to implement the test cases.</p>
<p>The standard input of the test cases is unconditionally connected to ‘/dev/zero’.</p> <h3>Meta-data</h3>
<p>The following list describes all meta-data properties interpreted internally by ATF. You are free to define new properties in your test cases and use them as you wish, but non-standard properties must be prefixed by ‘X-’.</p>
<dl> 
<dt>descr</dt> 
<dd>Type: textual. Required. <p>A brief textual description of the test case's purpose. Will be shown to the user in reports. Also good for documentation purposes.</p> </dd> 
<dt>has.cleanup</dt> 
<dd>Type: boolean. Optional. <p>If set to true, specifies that the test case has a cleanup routine that has to be executed by the runtime engine during the cleanup phase of the execution. This property is automatically set by the framework when defining a test case with a cleanup routine, so it should never be set by hand.</p> </dd> 
<dt>ident</dt> 
<dd>Type: textual. Required. <p>The test case's identifier. Must be unique inside the test program and should be short but descriptive.</p> </dd> 
<dt>require.arch</dt> 
<dd>Type: textual. Optional. <p>A whitespace separated list of architectures that the test case can be run under without causing errors due to an architecture mismatch.</p> </dd> 
<dt>require.config</dt> 
<dd>Type: textual. Optional. <p>A whitespace separated list of configuration variables that must be defined to execute the test case. If any of the required variables is not defined, the test case is <i>skipped</i>.</p> </dd> 
<dt>require.diskspace</dt> 
<dd>Type: integer. Optional. Specifies the minimum amount of available disk space needed by the test. The value can have a size suffix such as ‘K’, ‘M’, ‘G’ or ‘T’ to make the amount of bytes easier to type and read.</dd> 
<dt>require.files</dt> 
<dd>Type: textual. Optional. <p>A whitespace separated list of files that must be present to execute the test case. The names of these files must be absolute paths. If any of the required files is not found, the test case is <i>skipped</i>.</p> </dd> 
<dt>require.machine</dt> 
<dd>Type: textual. Optional. <p>A whitespace separated list of machine types that the test case can be run under without causing errors due to a machine type mismatch.</p> </dd> 
<dt>require.memory</dt> 
<dd>Type: integer. Optional. Specifies the minimum amount of physical memory needed by the test. The value can have a size suffix such as ‘K’, ‘M’, ‘G’ or ‘T’ to make the amount of bytes easier to type and read.</dd> 
<dt>require.progs</dt> 
<dd>Type: textual. Optional. <p>A whitespace separated list of programs that must be present to execute the test case. These can be given as plain names, in which case they are looked in the user's <code>PATH</code>, or as absolute paths. If any of the required programs is not found, the test case is <i>skipped</i>.</p> </dd> 
<dt>require.user</dt> 
<dd>Type: textual. Optional. <p>The required privileges to execute the test case. Can be one of ‘root’ or ‘unprivileged’.</p> <p>If the test case is running as a regular user and this property is ‘root’, the test case is <i>skipped</i>.</p> <p>If the test case is running as root and this property is ‘unprivileged’, the runtime engine will automatically drop the privileges if the ‘unprivileged-user’ configuration property is set; otherwise the test case is <i>skipped</i>.</p> </dd> 
<dt>timeout</dt> 
<dd>Type: integral. Optional; defaults to ‘300’. <p>Specifies the maximum amount of time the test case can run. This is particularly useful because some tests can stall either because they are incorrectly coded or because they trigger an anomalous behavior of the program. It is not acceptable for these tests to stall the whole execution of the test program.</p> <p>Can optionally be set to zero, in which case the test case has no run-time limit. This is discouraged.</p> </dd>
</dl> <h3>Environment</h3>
<p>Every time a test case is executed, several environment variables are cleared or reseted to sane values to ensure they do not make the test fail due to unexpected conditions. These variables are:</p>
<dl> 
<dt><code>HOME</code></dt> 
<dd>Set to the work directory's path.</dd> 
<dt><code>LANG</code></dt> 
<dd>Undefined.</dd> 
<dt><code>LC_ALL</code></dt> 
<dd>Undefined.</dd> 
<dt><code>LC_COLLATE</code></dt> 
<dd>Undefined.</dd> 
<dt><code>LC_CTYPE</code></dt> 
<dd>Undefined.</dd> 
<dt><code>LC_MESSAGES</code></dt> 
<dd>Undefined.</dd> 
<dt><code>LC_MONETARY</code></dt> 
<dd>Undefined.</dd> 
<dt><code>LC_NUMERIC</code></dt> 
<dd>Undefined.</dd> 
<dt><code>LC_TIME</code></dt> 
<dd>Undefined.</dd> 
<dt><code>TZ</code></dt> 
<dd>Hardcoded to ‘UTC’.</dd>
</dl> <h3>Work directories</h3>
<p>The test program always creates a temporary directory and switches to it before running the test case's body. This way the test case is free to modify its current directory as it wishes, and the runtime engine will be able to clean it up later on in a safe way, removing any traces of its execution from the system. To do so, the runtime engine will perform a recursive removal of the work directory without crossing mount points; if a mount point is found, the file system will be unmounted (if possible).</p> <h3>File creation mode mask (umask)</h3>
<p>Test cases are always executed with a file creation mode mask (umask) of ‘0022’. The test case's code is free to change this during execution.</p> <h2>SEE ALSO</h2>
<p>atf-test-program(1)</p>
