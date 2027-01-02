---
title: "IncomingDataQueue_SyncSourcesIterator(3)"
name: "incomingdataqueue_syncsourcesiterator"
section: "3"
letter: "i"
url: "/docs/linux/man/3-incomingdataqueue_syncsourcesiterator/"
description: "IncomingDataQueue::SyncSourcesIterator – iterator through the list of synchronizations sources in this session"
---

<p>IncomingDataQueue::SyncSourcesIterator – iterator through the list of synchronizations sources in this session</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;iqueue.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef std::forward_iterator_tag iterator_category
typedef SyncSource value_type
typedef std::ptrdiff_t difference_type
typedef const SyncSource * pointer
typedef const SyncSource &amp; reference</code></pre><h3>Public Member Functions</h3><pre><code>SyncSourcesIterator (SyncSourceLink *l=NULL)
SyncSourcesIterator (const SyncSourcesIterator &amp;si)
reference operator* () const
pointer operator-&gt; () const
SyncSourcesIterator &amp; operator++ ()
SyncSourcesIterator operator++ (int)</code></pre><h3>Friends</h3><pre><code>bool operator== (const SyncSourcesIterator &amp;l, const SyncSourcesIterator &amp;r)
bool operator!= (const SyncSourcesIterator &amp;l, const SyncSourcesIterator &amp;r)</code></pre><h2>Detailed Description</h2>
<p>iterator through the list of synchronizations sources in this session</p> <h2>Member Typedef Documentation</h2> <h3>typedef std::ptrdiff_t <b>IncomingDataQueue::SyncSourcesIterator::difference_type</b></h3> <h3>typedef std::forward_iterator_tag <b>IncomingDataQueue::SyncSourcesIterator::iterator_category</b></h3> <h3>typedef const <b>SyncSource</b>* <b>IncomingDataQueue::SyncSourcesIterator::pointer</b></h3> <h3>typedef const <b>SyncSource</b>&amp; <b>IncomingDataQueue::SyncSourcesIterator::reference</b></h3> <h3>typedef <b>SyncSource</b> <b>IncomingDataQueue::SyncSourcesIterator::value_type</b></h3> <h2>Constructor &amp; Destructor Documentation</h2> <h3>IncomingDataQueue::SyncSourcesIterator::SyncSourcesIterator (<b>SyncSourceLink</b> * l = NULL) [inline]</h3> <h3>IncomingDataQueue::SyncSourcesIterator::SyncSourcesIterator (const SyncSourcesIterator &amp; si) [inline]</h3> <h2>Member Function Documentation</h2> <h3><b>reference</b> IncomingDataQueue::SyncSourcesIterator::operator* () const [inline]</h3> <h3><b>SyncSourcesIterator</b> &amp; IncomingDataQueue::SyncSourcesIterator::operator++ () [inline]</h3> <h3><b>SyncSourcesIterator</b> IncomingDataQueue::SyncSourcesIterator::operator++ (int ) [inline]</h3> <h3><b>pointer</b> IncomingDataQueue::SyncSourcesIterator::operator-&gt; () const [inline]</h3> <h2>Friends And Related Symbol Documentation</h2> <h3>bool operator!= (const <b>SyncSourcesIterator</b> &amp; l, const <b>SyncSourcesIterator</b> &amp; r) [friend]</h3> <h3>bool operator== (const <b>SyncSourcesIterator</b> &amp; l, const <b>SyncSourcesIterator</b> &amp; r) [friend]</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
