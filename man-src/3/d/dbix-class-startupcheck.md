---
title: "DBIx::Class::StartupCheck(3)"
name: "dbix-class-startupcheck"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-startupcheck/"
description: "DBIx::Class::StartupCheck – Run environment checks on startup"
---

<p>DBIx::Class::StartupCheck – Run environment checks on startup</p> <h2>SYNOPSIS</h2>
<pre><code>  use DBIx::Class::StartupCheck;</code></pre><h2>DESCRIPTION</h2>
<p>This module used to check for, and if necessary issue a warning for, a particular bug found on Red Hat and Fedora systems using their system perl build. As of September 2008 there are fixed versions of perl for all current Red Hat and Fedora distributions, but the old check still triggers, incorrectly flagging those versions of perl to be buggy. A more comprehensive check has been moved into the test suite in &quot;t/99rh_perl_perf_bug.t&quot; and further information about the bug has been put in DBIx::Class::Manual::Troubleshooting.</p>
<p>Other checks may be added from time to time.</p>
<p>Any checks herein can be disabled by setting an appropriate environment variable. If your system suffers from a particular bug, you will get a warning message on startup sent to STDERR, explaining what to do about it and how to suppress the message. If you don't see any messages, you have nothing to worry about.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
