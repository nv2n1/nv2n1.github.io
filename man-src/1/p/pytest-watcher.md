---
title: "pytest-watcher(1)"
name: "pytest-watcher"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pytest-watcher/"
description: "pytest-watcher – Automatically rerun Python tests on code changes"
---

<p>pytest-watcher – Automatically rerun Python tests on code changes</p>
 <h2>DESCRIPTION</h2>
<p><b>pytest-watcher</b> is a tool to automatically rerun tests (using <b>pytest</b> by default) whenever your code changes. It is designed to be simple, effective, and compatible with most Python projects out of the box.</p>
<p>The watcher listens for file creation, deletion, modification, and move events. Upon detecting changes, it re-runs your tests with the most recent code state.</p>
<p>Unlike tools that rely on polling, <b>pytest-watcher</b> uses the native system file monitoring API (where supported) to efficiently detect file system events. For a list of supported platforms and caveats, see the watchdog documentation in the <b>LINKS</b> section.</p>
<p><b>pytest-watcher</b> offers an interactive mode with handy keyboard shortcuts.</p>
 <h2>USAGE</h2>
<p>Specify the path that you want to watch:</p>

<dl> 
 
<dd> <pre>ptw .
    </pre> <p>or</p>  </dd> 
 
<dd> <pre>ptw /home/repos/project
    </pre> <p><b>pytest-watcher</b> passes all arguments following <i>&lt;path&gt;</i> to the test runner (defaulting to <b>pytest</b>), except for its own reserved options (see <b>OPTIONS</b>). For example:</p>  </dd> 
 
<dd> <pre>ptw . -x --lf --nf
    </pre> <p>This will invoke the test runner as:</p>  </dd> 
 
<dd> <pre>pytest -x --lf --nf
    </pre>  </dd>
</dl> <h2>OPTIONS</h2>
<p>The following options are reserved for <b>pytest-watcher</b> and will not be passed to the test runner:</p>

<dl> 
<dt><b>--runner</b></dt> 
<dd>Specify an alternative test runner.  </dd> 
<dt><b>--patterns</b></dt> 
<dd>Specify file patterns to watch.  </dd> 
<dt><b>--ignore-patterns</b></dt> 
<dd>Specify file patterns to ignore.  </dd> 
<dt><b>--now</b></dt> 
<dd>Run tests immediately after starting the watcher.  </dd> 
<dt><b>--delay</b></dt> 
<dd>Specify the delay before running tests.  </dd> 
<dt><b>--clear</b></dt> 
<dd>Clear the terminal screen before each test run.  </dd> 
<dt><b>--notify-on-failure</b></dt> 
<dd>Send BEL notification on test run failure  </dd>
</dl> <h2>DEBUG</h2>
<p>Set `PTW_DEBUG=1` to enable debug-level logging for troubleshooting:</p>

<dl> 
 
<dd> <pre>PTW_DEBUG=1 ptw .
    </pre>  </dd>
</dl> <h2>LINKS</h2>
<p>Watchdog documentation: https://python-watchdog.readthedocs.io/en/stable/installation.html#supported-platforms-and-caveats</p>
 <h2>LICENSE</h2>
<p>MIT</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2021 Olzhas Arystanov</p>
 <h2>MAN PAGE</h2>
<p>Enkelena Haxhija (EnkelenaH) created this man page based on the upstream README</p>
