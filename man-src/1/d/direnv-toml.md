---
title: "direnv.toml(1)"
name: "direnv-toml"
section: "1"
letter: "d"
url: "/docs/linux/man/1-direnv-toml/"
description: "direnv.toml – the direnv configuration file"
---

<p>direnv.toml – the direnv configuration file</p>
 <h2>DESCRIPTION</h2>
<p>A configuration file in TOML ⟨https://github.com/toml-lang/toml⟩ format to specify a variety of configuration options for direnv. The file is read from <b>$XDG_CONFIG_HOME/direnv/direnv.toml</b> (typically ~/.config/direnv/direnv.toml).</p>

 
<p>For versions v2.21.0 and below use config.toml instead of direnv.toml</p>
  <h2>FORMAT</h2>
<p>See the TOML GitHub Repository ⟨https://github.com/toml-lang/toml⟩ for details about the syntax of the configuration file.</p>
 <h2>CONFIG</h2>
<p>The configuration is specified in sections which each have their own top-level tables ⟨https://github.com/toml-lang/toml#table⟩, with key/value pairs specified in each section.</p>

<p>Example:</p>

<pre>[section]
key = &quot;value&quot;
</pre>

<p>The following sections are supported:</p>
 <h2>[global]</h2> <h3><b>bash_path</b></h3>
<p>This allows one to hard-code the position of bash. It maybe be useful to set this to avoid having direnv to fail when PATH is being mutated.</p>
 <h3><b>disable_stdin</b></h3>
<p>If set to <b>true</b>, stdin is disabled (redirected to /dev/null) during the <b>.envrc</b> evaluation.</p>
 <h3><b>load_dotenv</b></h3> 
<p>direnv &gt;= 2.31.0 is required</p>
 
<p>If set to <b>true</b>, also look for and load <b>.env</b> files on top of the <b>.envrc</b> files. If both <b>.envrc</b> and <b>.env</b> files exist, the <b>.envrc</b> will always be chosen first.</p>
 <h3><b>strict_env</b></h3>
<p>If set to <b>true</b>, the <b>.envrc</b> will be loaded with <b>set -euo pipefail</b>. This option will be the default in the future.</p>
 <h3><b>warn_timeout</b></h3>
<p>Specify how long to wait before warning the user that the command is taking too long to execute. Defaults to &quot;5s&quot;.</p>

<p>A duration string is a possibly signed sequence of decimal numbers, each with optional fraction and a unit suffix, such as &quot;300ms&quot;, &quot;-1.5h&quot; or &quot;2h45m&quot;. Valid time units are &quot;ns&quot;, &quot;us&quot; (or &quot;µs&quot;), &quot;ms&quot;, &quot;s&quot;, &quot;m&quot;, &quot;h&quot;.</p>

<p>This feature is disabled if the duration is lower or equal to zero. Will be overwritten if the environment variable <b>DIRENV_WARN_TIMEOUT</b> is set to any of the above values.</p>
 <h3><b>hide_env_diff</b></h3>
<p>Set to <b>true</b> to hide the diff of the environment variables when loading the <b>.envrc</b>. Defaults to <b>false</b>.</p>
 <h3><b>log_format</b></h3>
<p>Sets the log format for direnv outputs. Set to &quot;-&quot; to disable normal logging.</p>

 
<p>direnv &gt;= 2.36.0 is required</p>
  <h3><b>log_filter</b></h3>
<p>A Regexp that can be used to filter out some of the logs.</p>

 
<p>direnv &gt;= 2.36.0 is required</p>
  <h2>[whitelist]</h2>
<p>Specifying whitelist directives marks specific directory hierarchies or specific directories as &quot;trusted&quot; -- direnv will evaluate any matching .envrc files regardless of whether they have been specifically allowed. <b>This feature should be used with great care</b>, as anyone with the ability to write files to that directory (including collaborators on VCS repositories) will be able to execute arbitrary code on your computer.</p>

<p>There are two types of whitelist directives supported:</p>
 <h3><b>prefix</b></h3>
<p>Accepts an array of strings. If any of the strings in this list are a prefix of an .envrc file's absolute path, that file will be implicitly allowed, regardless of contents or past usage of <b>direnv allow</b> or <b>direnv deny</b>.</p>

<p>Example:</p>

<pre>[whitelist]
prefix = [ &quot;/home/user/code/project-a&quot;, &quot;~/code/project-b&quot; ]
</pre>

<p>In this example, the following .envrc files will be implicitly allowed:</p>
<ul> <li><b>/home/user/code/project-a/.envrc</b></li> <li><b>/home/user/code/project-a/subdir/.envrc</b></li> <li><b>~/code/project-b/.envrc</b></li> <li><b>~/code/project-b/subdir/.envrc</b></li> <li>and so on  </li>
</ul>
<p>In this example, the following .envrc files will not be implicitly allowed (although they can be explicitly allowed by running <b>direnv allow</b>):</p>
<ul> <li><b>/home/user/project-c/.envrc</b></li> <li><b>/opt/random/.envrc</b>  </li>
</ul> <h3><b>exact</b></h3>
<p>Accepts an array of strings. Each string can be a directory name or the full path to an .envrc file. If a directory name is passed, it will be treated as if it had been passed as itself with <b>/.envrc</b> appended. After resolving the filename, each string will be checked for being an exact match with an .envrc file's absolute path. If they match exactly, that .envrc file will be implicitly allowed, regardless of contents or past usage of <b>direnv allow</b> or <b>direnv deny</b>.</p>

<p>Example:</p>

<pre>[whitelist]
exact = [ &quot;/home/user/project-a/.envrc&quot;, &quot;~/project-b/subdir-a&quot; ]
</pre>

<p>In this example, the following .envrc files will be implicitly allowed, and no others:</p>
<ul> <li><b>/home/user/code/project-a/.envrc</b></li> <li><b>~/project-b/subdir-a</b>  </li>
</ul>
<p>In this example, the following .envrc files will not be implicitly allowed (although they can be explicitly allowed by running <b>direnv allow</b>):</p>
<ul> <li><b>/home/user/code/project-b/subproject-c/.envrc</b></li> <li><b>~/code/.envrc</b>  </li>
</ul> <h2>COPYRIGHT</h2>
<p>MIT licence - Copyright (C) 2019 @zimbatm and contributors</p>
 <h2>SEE ALSO</h2>
<p>direnv(1), direnv-stdlib(1)</p>
