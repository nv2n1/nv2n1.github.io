---
title: "RTPApplication_ParticipantsIterator(3)"
name: "rtpapplication_participantsiterator"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtpapplication_participantsiterator/"
description: "RTPApplication::ParticipantsIterator – Iterator through the list of participants in this session."
---

<p>RTPApplication::ParticipantsIterator – Iterator through the list of participants in this session.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sources.h&gt;</code></pre><h3>Public Types</h3><pre><code>typedef std::forward_iterator_tag iterator_category
typedef Participant value_type
typedef std::ptrdiff_t difference_type
typedef const Participant * pointer
typedef const Participant &amp; reference</code></pre><h3>Public Member Functions</h3><pre><code>ParticipantsIterator (ParticipantLink *p=NULL)
ParticipantsIterator (const ParticipantsIterator &amp;pi)
reference operator* () const
pointer operator-&gt; () const
ParticipantsIterator &amp; operator++ ()
ParticipantsIterator operator++ (int)</code></pre><h3>Friends</h3><pre><code>bool operator== (const ParticipantsIterator &amp;l, const ParticipantsIterator &amp;r)
bool operator!= (const ParticipantsIterator &amp;l, const ParticipantsIterator &amp;r)</code></pre><h2>Detailed Description</h2>
<p>Iterator through the list of participants in this session.</p>
<p>Somehow resembles and standard const_iterator</p> <h2>Member Typedef Documentation</h2> <h3>typedef std::ptrdiff_t <b>RTPApplication::ParticipantsIterator::difference_type</b></h3> <h3>typedef std::forward_iterator_tag <b>RTPApplication::ParticipantsIterator::iterator_category</b></h3> <h3>typedef const <b>Participant</b>* <b>RTPApplication::ParticipantsIterator::pointer</b></h3> <h3>typedef const <b>Participant</b>&amp; <b>RTPApplication::ParticipantsIterator::reference</b></h3> <h3>typedef <b>Participant</b> <b>RTPApplication::ParticipantsIterator::value_type</b></h3> <h2>Constructor &amp; Destructor Documentation</h2> <h3>RTPApplication::ParticipantsIterator::ParticipantsIterator (ParticipantLink * p = NULL) [inline]</h3> <h3>RTPApplication::ParticipantsIterator::ParticipantsIterator (const ParticipantsIterator &amp; pi) [inline]</h3> <h2>Member Function Documentation</h2> <h3><b>reference</b> RTPApplication::ParticipantsIterator::operator* () const [inline]</h3> <h3><b>ParticipantsIterator</b> &amp; RTPApplication::ParticipantsIterator::operator++ () [inline]</h3> <h3><b>ParticipantsIterator</b> RTPApplication::ParticipantsIterator::operator++ (int ) [inline]</h3> <h3><b>pointer</b> RTPApplication::ParticipantsIterator::operator-&gt; () const [inline]</h3> <h2>Friends And Related Symbol Documentation</h2> <h3>bool operator!= (const <b>ParticipantsIterator</b> &amp; l, const <b>ParticipantsIterator</b> &amp; r) [friend]</h3> <h3>bool operator== (const <b>ParticipantsIterator</b> &amp; l, const <b>ParticipantsIterator</b> &amp; r) [friend]</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for ccRTP from the source code.</p>
