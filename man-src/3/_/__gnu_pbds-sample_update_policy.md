---
title: "__gnu_pbds::sample_update_policy(3)"
name: "__gnu_pbds-sample_update_policy"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__gnu_pbds-sample_update_policy/"
description: "__gnu_pbds::sample_update_policy – A sample list-update policy."
---

<p>__gnu_pbds::sample_update_policy – A sample list-update policy.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sample_update_policy.hpp&gt;</code></pre><h3>Public Member Functions</h3><p>sample_update_policy () Default constructor. sample_update_policy (const sample_update_policy &amp;) Copy constructor. void swap (sample_update_policy &amp;other) Swaps content.</p><h3>Protected Types</h3><pre><code>typedef some_metadata_type metadata_type
Metadata on which this functor operates.</code></pre><h3>Protected Member Functions</h3><p>metadata_type operator() () const Creates a metadata object. bool operator() (metadata_reference) const Decides whether a metadata object should be moved to the front of the list. A list-update based containers object will call this method to decide whether to move a node to the front of the list. The method shoule return true if the node should be moved to the front of the list.</p><h2>Detailed Description</h2>
<p>A sample list-update policy.</p> <h2>Member Typedef Documentation</h2> <h3>typedef some_metadata_type <b>__gnu_pbds::sample_update_policy::metadata_type</b> [protected]</h3>
<p>Metadata on which this functor operates.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>__gnu_pbds::sample_update_policy::sample_update_policy ()</h3>
<p>Default constructor.</p>
<p>Referenced by <b>sample_update_policy()</b>, and <b>swap()</b>.</p> <h3>__gnu_pbds::sample_update_policy::sample_update_policy (const sample_update_policy &amp; )</h3>
<p>Copy constructor.</p>
<p>References <b>sample_update_policy()</b>.</p> <h2>Member Function Documentation</h2> <h3><b>metadata_type</b> __gnu_pbds::sample_update_policy::operator() () const [protected]</h3>
<p>Creates a metadata object.</p> <h3>bool __gnu_pbds::sample_update_policy::operator() (metadata_reference ) const [protected]</h3>
<p>Decides whether a metadata object should be moved to the front of the list. A list-update based containers object will call this method to decide whether to move a node to the front of the list. The method shoule return true if the node should be moved to the front of the list.</p> <h3>void __gnu_pbds::sample_update_policy::swap (<b>sample_update_policy</b> &amp; other) [inline]</h3>
<p>Swaps content.</p>
<p>References <b>sample_update_policy()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
