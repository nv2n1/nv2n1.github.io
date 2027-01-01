---
title: "rpm-version(7)"
name: "rpm-version"
section: "7"
letter: "r"
url: "/docs/linux/man/7-rpm-version/"
description: "rpm-version – RPM version system"
---

<p><b>rpm-version</b> - RPM version system</p> <h2>SYNOPSIS</h2>
<pre><code>[EPOCH:]VERSION[-RELEASE]</code></pre><h2>DESCRIPTION</h2>
<p>A label known as <i>EVR</i> is used to refer to software versions in RPM, consisting of up to three <i>components</i>:</p>

<ul> <li><i>VERSION</i> reflects the actual packaged software version.</li> <li><i>RELEASE</i> reflects packaging revisions within that software version.</li> <li><i>EPOCH</i> is an artificial override to allow working around versioning anomalies.</li>
</ul>
<p>Only the <i>VERSION</i> component is mandatory in an <i>EVR</i> label. All RPM packages have a <i>VERSION</i> and a <i>RELEASE</i>, however.</p> <h3>Version</h3>
<p>The <i>VERSION</i> string reflects the actual packaged software version.</p>
<p>The string consists of ASCII alphanumeric characters, optionally <i>segmented</i> with the <i>separators</i> period (<b>.</b>), underscore (<b>_</b>) and the plus sign (<b>+</b>), and <i>operators</i> tilde (<b>~</b>) and caret (<b>^</b>).</p>
<p>The <i>operators</i> are used to map pre- and post-release version strings into a coherent upgrade.</p>
<p>Notably, the dash character (<b>-</b>) can NOT be used in <i>VERSION</i> or <i>RELEASE</i> as it is the component separator.</p> <h3>Release</h3>
<p>The <i>RELEASE</i> reflects a revision within a single software version. Ideally, <i>RELEASE</i> is a simple integer that is incremented whenever changes are made to a package, and should be reset (to 1) whenever the software version changes.</p>
<p>Technically, the format is exactly the same as for <i>VERSION</i>.</p> <h3>Epoch</h3>
<p>The <i>EPOCH</i> is a non-negative integer, separated from the version with a colon (<b>:</b>). It's the most significant part of an <i>EVR</i>, skewing version comparison to make an older version to appear newer. It's sometimes necessary to work around version anomalies such as a software project changing its versioning scheme, but also packaging errors.</p>
<p>An omitted <i>EPOCH </i> has an implicit value of zero.</p>
<p>The epoch should be only used as a last resort. It violates the principle of least surprise, and changing it requires all related versioned dependencies in other packages to be updated accordingly.</p> <h3>Comparing</h3>
<p>Two <i>EVR</i>s are compared left to right, one component at a time. The components are compared left to right, a <i>segment</i> at a time. The comparison stops as soon as a segment or component level difference is found, so if eg. the epochs differ, the rest of the <i>EVR</i> is not considered at all.</p>
<p>Within components, consecutive alphabetic characters and consecutive numbers form <i>implicit segments</i>. <i>Explicit segments</i> are denoted by <i>separators</i> and <i>operators</i>. Numeric segments are compared numerically as integers with leading zeros ignored, otherwise lexicographical comparison is used. That is, <b>abc123</b> consists of two segments: <b>abc</b> and <b>123</b> and is equal to <b>abc0123</b>, <b>abc.123</b> and <b>abc.000123</b> despite difference in appearance.</p>
<p>Numeric segments are considered newer than alphabetic segments regardless of the actual content. When otherwise equal, the component with more segments is considered newer, and similarly an <i>EVR</i> with more components is considered newer. For example, <b>0.0</b> is newer than <b>0</b> and <b>1.xyz</b> is older than <b>1.0</b> but newer than <b>1</b>.</p>
<p>The segment <i>separator</i> characters are not compared, so they can be used interchangeably, and multiple consecutive separators are treated as if only one separator was used. Thus, <b>1.0</b> is equal to <b>1+0</b> and <b>1+.+0</b>.</p>
<p>The tilde operator causes a segment to sort older, and is used for <i>pre-release versions</i>. For example <b>2.0~beta1</b> is older than <b>2.0</b> or <b>2.0~rc1</b>, and newer than <b>1.0</b>. The caret operator is essentially the opposite of tilde. It causes a segment to sort newer, and is used for <i>post-release snapshots</i> that exist between actual software releases. For example, <b>2.0^150825</b> is newer than <b>2.0</b> but older than <b>2.0.1</b>.</p> <h2>EXAMPLES</h2>
<p><b>123</b></p>
<p>A simple one-segment version <b>123</b>. Newer than <b>99</b>, older than <b>321</b>.</p>
<p><b>1.0.1</b></p>
<p>A segmented version string <b>1.0.1</b>, such as commonly used in software projects to indicate major.minor.micro semantics. Newer than <b>1.0</b>, older than <b>1.0.2</b>.</p>
<p><b>2.60.1-1</b></p>
<p>First release of version <b>2.60.1</b>. Newer than <b>2.0</b> or <b>2.60</b>, but older than <b>3.0</b>.</p>
<p><b>1.0-5</b></p>
<p>Fifth release of version <b>1.0</b>, newer than <b>1.0</b> or <b>1.0-1</b>, older than <b>1.0.1</b>.</p>
<p><b>5:3.0-1</b></p>
<p>First release of version <b>3.0</b>, with epoch of <b>5</b>. Newer than for <b>6.0-1</b>, or <b>4:6.0-1</b>, older than <b>5:3.1-1</b>.</p>
<p><b>1.0~beta2</b></p>
<p>Pre-release <b>beta2</b> of version <b>1.0</b>. Newer than <b>0.99</b> and <b>1.0~beta1</b>, older than <b>1.0</b>.</p>
<p><b>2.0^20250611</b></p>
<p>Post-release snapshot <b>20250611</b> of version <b>2.0</b>. Newer than <b>2.0</b>, older than <b>2.0.1</b>.</p> <h2>BUGS</h2>
<p>Various non-obvious behaviors and dark corners exist within the version comparison algorithm, but are difficult to address due to high risk of breaking existing packages:</p>

<ul> <li>Non-ASCII characters are ignored and thus equal: <b>1.1.α</b> equals <b>1.1.β</b> and even <b>1.1.ββ</b>. <b><a href="/docs/linux/man/1-rpmbuild/">rpmbuild</a></b>(1) rejects such EVRs but it's possible to encounter &quot;illegal&quot; values via API usage, very old packages and packages created with 3rd party tools.</li> <li>Implicit segments can be deceptive: <b>1.f</b> is newer than <b>1c.f</b>. The result becomes more obvious by making the segments explicit: <b>1.f</b> is newer than <b>1.c.f</b> because the segments are compared one by one, and <b>c</b> sorts lower than <b>f</b> lexicographically.</li>
</ul>
<p><b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8) <b><a href="/docs/linux/man/1-rpmbuild/">rpmbuild</a></b>(1) <b><a href="/docs/linux/man/1-rpmsort/">rpmsort</a></b>(1)</p>
<p><b>http://www.rpm.org/</b></p>
