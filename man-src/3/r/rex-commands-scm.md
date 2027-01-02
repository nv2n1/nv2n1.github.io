---
title: "Rex::Commands::SCM(3)"
name: "rex-commands-scm"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-commands-scm/"
description: "Rex::Commands::SCM – Sourcecontrol for Subversion and Git."
---

<p>Rex::Commands::SCM – Sourcecontrol for Subversion and Git.</p> <h2>DESCRIPTION</h2>
<p>With this module you can checkout subversion and git repositories.</p>
<p>Version &lt;= 1.0: All these functions will not be reported.</p>
<p>All these functions are not idempotent.</p> <h2>SYNOPSIS</h2>
<pre><code> use Rex::Commands::SCM;
 set repository =&gt; "myrepo",
    url =&gt; 'git@foo.bar:myrepo.git';
 set repository =&gt; "myrepo2",
    url      =&gt; "https://foo.bar/myrepo",
    type     =&gt; "subversion",
    username =&gt; "myuser",
    password =&gt; "mypass";
 task "checkout", sub {
   checkout "myrepo";
   checkout "myrepo",
     path =&gt; "webapp";
   checkout "myrepo",
     path   =&gt; "webapp",
     branch =&gt; 1.6;    # branch only for git
   # For Git only, will replay any local commits on top of pulled commits
   checkout "myrepo",
     path   =&gt; "script_dir",
     rebase =&gt; TRUE;
   checkout "myrepo2";
 };</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>checkout($name, %data);</h3>
<p>With this function you can checkout a repository defined with <i>set repository</i>. See Synopsis.</p>
