---
title: "alr-config(1)"
name: "alr-config"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alr-config/"
description: "alr-config – List, Get, Set or Unset configuration options"
---

<p>alr-config – List, Get, Set or Unset configuration options</p> <h2>SYNOPSIS</h2>
<pre><code>alr config [options] [--list] [--show-origin] [key_regex] | --get &lt;key&gt; | --set &lt;key&gt; &lt;value&gt; | --unset &lt;key&gt;</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>--list</dt> 
<dd>List configuration options</dd> 
<dt>--show-origin</dt> 
<dd>Show origin of configuration values in --list</dd> 
<dt>--get</dt> 
<dd>Print value of a configuration option</dd> 
<dt>--set</dt> 
<dd>Set a configuration option</dd> 
<dt>--unset</dt> 
<dd>Unset a configuration option</dd> 
<dt>--global</dt> 
<dd>Set and Unset global configuration instead of the local one</dd> 
<dt>--builtins-doc</dt> 
<dd>Print Markdown list of built-in configuration options</dd>
</dl> <h2>GLOBAL OPTIONS</h2>
<dl> 
<dt>-c, --config=<i>ARG</i></dt> 
<dd>Override configuration folder location</dd> 
<dt>-f, --force</dt> 
<dd>Keep going after a recoverable troublesome situation</dd> 
<dt>-h, --help</dt> 
<dd>Display general or command-specific help</dd> 
<dt>-n, --non-interactive</dt> 
<dd>Assume default answers for all user prompts</dd> 
<dt>--no-color</dt> 
<dd>Disables colors in output</dd> 
<dt>--no-tty</dt> 
<dd>Disables control characters in output</dd> 
<dt>--prefer-oldest</dt> 
<dd>Prefer oldest versions instead of newest when resolving dependencies</dd> 
<dt>--version</dt> 
<dd>Displays version and exits</dd> 
<dt>-q</dt> 
<dd>Limit output to errors</dd> 
<dt>-v</dt> 
<dd>Be more verbose (use twice for extra detail)</dd> 
<dt>-d, --debug[]</dt> 
<dd>Enable debug-specific log messages</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Provides a command line interface to the Alire configuration option files.</p>
<p>Option names (keys) can use lowercase and uppercase alphanumeric characters from the Latin alphabet. Underscores and dashes can also be used except as first or last character. Dot '.' is used to specify sub-categories, e.g. 'user.name' or 'user.email'. Option values can be integers, float, Boolean (true or false) or strings. The type detection is automatic, e.g. 10 is integer, 10.1 is float, true is Boolean. You can force a value to be set a string by using double-quotes, e.g. &quot;10.1&quot; or &quot;true&quot;. Extra type checking is used for built-in options (see below). Built-in configuration options:</p> <h3>index.auto_community [Boolean]</h3>
<p>When unset (default) or true, the community index will be added automatically when required if no other index is configured.</p> <h3>user.name [String]</h3>
<p>User full name. Used for the authors and maintainers field of a new crate.</p> <h3>user.email [Email address]</h3>
<p>User email address. Used for the authors and maintainers field of a new crate.</p> <h3>user.github_login [GitHub login]</h3>
<p>User GitHub login/username. Used to for the maintainers-logins field of a new crate.</p> <h3>editor.cmd [String]</h3>
<p>Editor command and arguments for editing crate code (alr edit). The executables and arguments are separated by a single space character. The token ${GPR_FILE} is replaced by a path to the project file to open.</p> <h3>msys2.do_not_install [Boolean]</h3>
<p>If true, Alire will not try to automatically install msys2 system package manager. (Windows only)</p> <h3>msys2.install_dir [Absolute path]</h3>
<p>Directory where Alire will detect and/or install msys2 system package manager. (Windows only)</p> <h3>msys2.installer [String]</h3>
<p>Filename of the executable msys2 installer, e.g. 'msys2-x86_64-20220319.exe'. (Windows only)</p> <h3>msys2.installer_url [String]</h3>
<p>URL of the executable msys2 installer, e.g. 'https://github.com/msys2/msys2- installer/releases/download/2022-03-19/msys2-x86_64-20220319.exe'. (Windows only)</p> <h3>update-manually-only [Boolean]</h3>
<p>If true, Alire will not attempt to update dependencies even after the manifest is manually edited, or when no valid solution has been ever computed. All updates have to be manually requested through `alr update`</p> <h3>distribution.disable_detection [Boolean]</h3>
<p>If true, Alire will report an unknown distribution and will not attempt to use the system package manager.</p> <h3>solver.autonarrow [Boolean]</h3>
<p>If true, `alr with` will replace 'any' dependencies with the appropriate caret/tilde dependency.</p> <h3>warning.caret [Boolean]</h3>
<p>If true, Alire will warn about the use of caret (^) for pre-1 dependencies.</p> <h3>warning.old_index [Boolean]</h3>
<p>When unset (default) or true, a warning will be emitted when using a compatible index with a lower version than the newest known.</p> <h3>toolchain.assistant [Boolean]</h3>
<p>If true, and assistant to select the default toolchain will run when first needed.</p>
 <h2>SEE ALSO</h2>
<p><i>alr(1)</i>, <i>alr-printenv(1)</i>, <i>alr-toolchain(1)</i>, <i>alr-version(1)</i>, <i>gprbuild(1)</i></p> <h2>AUTHOR</h2>
<p>Generated with generate-man from Alire execution</p>
