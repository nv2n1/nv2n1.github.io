---
title: "mini-buildd-debug-build(8)"
name: "mini-buildd-debug-build"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mini-buildd-debug-build/"
description: "mini-buildd-debug-build – Enter sbuild environment for given buildrequest changes file (manually debug failed builds)."
---

<p>mini-buildd-debug-build – Enter sbuild environment for given buildrequest changes file (manually debug failed builds).</p> <h2>DESCRIPTION</h2>
<p>usage: mini-buildd-debug-build [-h] [--version] [-l LOG_LEVEL]</p>
<dl> 
<dt>[-U DEDICATED_USER]</dt> 
<dd>[-s {chroot-setup,chroot-update-failed,build-deps-failed,starting-build,build-failed,finished-build,chroot-cleanup}] [-u USER] [-p EXTRA_PACKAGE] BUILDREQUEST</dd>
</dl>
<p>Enter sbuild environment for given buildrequest changes file (manually debug failed builds).</p> <h3>positional arguments:</h3>
<dl> 
<dt>BUILDREQUEST</dt> 
<dd>Buildrequest changes file path</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-l</b>, <b>--log-level</b> LOG_LEVEL</dt> 
<dd>set log level (if none given, ['WARNING', 'mini_buildd.INFO'] is applied by default). May also be given as ``&lt;logger&gt;.&lt;level&gt;`` to effect individual loggers only, and multiple times (check existing logs for actual logger names). (default: None)</dd> 
<dt><b>-U</b>, <b>--dedicated-user</b> DEDICATED_USER</dt> 
<dd>Force a custom dedicated user name (to run as a different user than 'mini-buildd'). (default: mini-buildd)</dd> 
<dt><b>-s</b>, <b>--sbuild-hook</b> {chroot-setup,chroot-update-failed,build-deps-failed,starting-build,build-failed,finished-build,chroot-cleanup}</dt> 
<dd>Sbuild hook to drop for shell (see ``man sbuild``) (default: starting-build)</dd> 
<dt><b>-u</b>, <b>--user</b> USER</dt> 
<dd>User to use for post-build shell (default: mini-buildd)</dd> 
<dt><b>-p</b>, <b>--extra-package</b> EXTRA_PACKAGE</dt> 
<dd>Extra package to install (may be given multiple times) (default: [])</dd>
</dl>
