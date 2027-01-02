---
title: "Mail::ListDetector::Detector::Base(3)"
name: "mail-listdetector-detector-base"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-listdetector-detector-base/"
description: "Mail::ListDetector::Detector::Base – base class for mailing list detectors"
---

<p>Mail::ListDetector::Detector::Base – base class for mailing list detectors</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::ListDetector::Detector::Base;</code></pre><h2>DESCRIPTION</h2>
<p>Abstract base class for mailing list detectors, should not be instantiated directly.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Provides a simple constructor for the class. Accepts an optional data argument and stores that argument in the object if it is supplied.</p> <h3><b>match()</b></h3>
<p>This just dies, and should be implemented in any subclass.</p> <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Michael Stevens - michael@etla.org.</p>
