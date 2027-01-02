---
title: "zmk.Coverity(5)"
name: "zmk-coverity"
section: "5"
letter: "z"
url: "/docs/linux/man/5-zmk-coverity/"
description: "Coverity – Module for interacting with Coverity static analysis tool"
---

<p><code>Coverity</code> – Module for interacting with Coverity static analysis tool</p> <h2>SYNOPSIS</h2>
<pre><code>include z.mk
# additional definitions required
$(eval $(call ZMK.Import,Coverity))</code></pre><h2>DESCRIPTION</h2>
<p>The module <code>Coverity</code> allows preparing and uploading scan artifacts to a hosted coverity instance.</p> <h2>TARGETS</h2>
<p>This module provides the following targets.</p> <h3>upload-coverity-scan</h3>
<p>This <i>phony</i> target uses <code>curl</code> to upload the archived scan artifacts to the coverity scanning service.</p> <h3>clean</h3>
<p>This <i>phony</i> target removes the <code>cov-int</code> directory as well as the <code>cov-int.$(NAME)-$(VERSION).tar.gz</code> archive.</p> <h3>cov-int</h3>
<p>This target invokes the <code>cov-build</code> program to forcibly re-build the whole project and collect information for analysis.</p> <h3>cov-int.$(NAME)-$(VERSION).tar.gz</h3>
<p>This target archives the <code>cov-int</code> directory.</p> <h2>VARIABLES</h2>
<p>This module provides the following variables.</p> <h3>Coverity.Sources</h3>
<p>List of source files to consider as analysis dependency.</p>
<p>There is no default value. This variable must be set before importing the module.</p> <h3>Coverity.ProjectName</h3>
<p>Name of the project registered on the Coverity instance</p>
<p>There is no default value. This variable must be set before importing the module.</p> <h3>Coverity.Email</h3>
<p>E-mail address of the project maintainer, as registered on the Coverity instance.</p>
<p>There is no default value. This variable must be set before importing the module.</p> <h3>Coverity.Token</h3>
<p>The token used to authorize uploads of scan artifacts.</p>
<p>There is no default value. This variable must be set before importing the module.</p> <h3>Coverity.ScanURL</h3>
<p>The URL used for submitting scan artifacts.</p>
<p>The default value is <i>https://scan.coverity.com/builds</i></p> <h2>BUGS</h2>
<p>This module uses recursive make invocation and is therefore not safe to execute concurrently with other scanners that use this strategy.</p> <h2>EXAMPLES</h2>
<p>The following example shows how Coverity can be used to scan a sample project. The code assumes that local installation of coverity scanner is in <i>/opt/cov-analysis-linux64-2019.03</i>. The project name, maintainer email are provided in-line but the authentication token is expected to be provided through the environment variable <code>COVERITY_TOKEN</code>.</p> <pre>include z.mk
COVERITY_TOKEN ?=
ifneq (,$(COVERITY_TOKEN))  # enable coverity if secret token is available
Coverity.Sources=foo.c
Coverity.ProjectName=foo
Coverity.Email=maintainer@example.com
Coverity.Token=$(COVERITY_TOKEN)
cov-int: PATH := $(PATH):/opt/cov-analysis-linux64-2019.03/bin
$(eval $(call ZMK.Import,Coverity))
endif</pre> <h2>HISTORY</h2>
<p>The <code>Coverity</code> module first appeared in zmk 0.1</p> <h2>AUTHORS</h2>
<p>Zygmunt Krynicki &lt;<a href="mailto:me@zygoon.pl">me@zygoon.pl</a>&gt;</p>
