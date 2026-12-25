---
title: "user-session-migration(1)"
name: "user-session-migration"
section: "1"
letter: "u"
url: "/docs/linux/man/1-user-session-migration/"
description: "user-session-migration – Migrate in-session user data."
---

<p>user-session-migration – Migrate in-session user data.</p>
 <h2>SYNOPSIS</h2>
<pre><code>user-session-migration [options]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>user-session-migration</b> program can be used to migrate in-session user data when a program is evolving its configuration, or needing to have files moved and so on. This program is generally autostarted at the very beginning of the session and integrates caching capabilities.</p>
<p>The general usage is to ship an executable file in XDG_DATA_DIR/user-session-migration/scripts. This one will be executed the next time the user log into the session. It will executes all executable files there in ascii order, one after another.</p>
<p>If a scripts exits with a non-zero exit code, the migration will be retried again at next login and an error will be reported. In case a scripts exits with the special exit-code 77, it will be considered an explicit skip, and no error will be reported.</p>
<p>Even if the program tries to cache some timestamp and scripts to not be launched twiced (they are skipped on subsequent runs), the executables file should be idempotent.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--dry-run</b></dt> 
<dd>This parameter enables to run the user-session-migration tool without really launching the scripts and marking them are migrated. It's generally used with --verbose for debugging purposes.  </dd> 
<dt><b>--file</b> <i>filename</i></dt> 
<dd>This parameter, followed by a path or filename, tells sesions-migration to only consider that script file and ignoring XDG_DATA_DIR. It won't log as well this special file as being migrated.  </dd> 
<dt><b>--help</b></dt> 
<dd>Display a quick command help.  </dd> 
<dt><b>--verbose</b></dt> 
<dd>Show a lot of verbose information. It can be used by the user to debug configuration issues;  </dd>
</dl>
