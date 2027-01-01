---
title: "Test::Lintian::Helper(3)"
name: "test-lintian-helper"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-lintian-helper/"
description: "Test::Lintian::Helper – Helper functions for various testing parts"
---

<p>Test::Lintian::Helper -- Helper functions for various testing parts</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::Lintian::Helper qw(get_latest_policy);
  my $policy_version = get_latest_policy();</code></pre><h2>DESCRIPTION</h2>
<p>Helper functions for preparing and running Lintian tests.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt><b>cache_dpkg_architecture_values()</b></dt> 
<dd>Ensures that the output from dpkg-architecture has been cached.</dd> 
<dt><b>get_latest_policy()</b></dt> 
<dd>Returns a list with two elements. The first is the most recent version of the Debian policy. The second is its effective date.</dd> 
<dt><b>get_recommended_debhelper_version()</b></dt> 
<dd>Returns the version of debhelper recommended in 'debhelper/compat-level' via Lintian::Data, relative to the established LINTIAN_BASE.</dd> 
<dt>copy_dir_contents(SRC_DIR, TARGET_DIR)</dt> 
<dd>Populates TARGET_DIR with files/dirs from SRC_DIR, preserving all attributes but dereferencing links. For an empty directory, no dummy file is required.</dd> 
<dt>rfc822date(EPOCH)</dt> 
<dd>Returns a string with the date and time described by EPOCH, formatted according to RFC822.</dd>
</dl>
