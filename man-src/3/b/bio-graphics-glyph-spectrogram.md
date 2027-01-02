---
title: "Bio::Graphics::Glyph::spectrogram(3)"
name: "bio-graphics-glyph-spectrogram"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-graphics-glyph-spectrogram/"
description: "Bio::Graphics::Glyph::spectrogram – The \"spectrogram\" glyph"
---

<p>Bio::Graphics::Glyph::spectrogram – The &quot;spectrogram&quot; glyph</p> <h2>SYNOPSIS</h2>
<pre><code>  See L&lt;Bio::Graphics::Panel&gt;, L&lt;Bio::Graphics::Glyph&gt;
      and L&lt;Bio::Graphics::Browser::Plugin::Spectrogram&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This glyph is designed to draw DNA spectrograms for the Spectrogram plugin. It is not meant to be used as a standalone glyph and has few public options. Most of the glyph's behavior is controlled via the spectrogram plugin.</p>
<p>The glyph expects unaggregated 1D spectrogram features, each of which is a vertical column, with one row for each integer frequency. The number of frequencies is controlled by the window size and/or the Spectrogram plugin. The width of the feature corresponds to the size of the overlap between adjacent windows. The values for each frequency are in four channels, one for each base. The color of each row (&quot;spot&quot;) represents the dominant base(s) and the intensity represents the magnitude of the signal at that frequency</p>
<p>The entire 2D spectrogram is a series of unaggregated, unbumped 1D spectrogram features.</p>
<p>The spectrogram glyph assigns colors using the HSV color space, where an angular coordinate for hue is assigned to each base (G yellow [60]; A blue [240]; C green [120]; T red[0/360]). The saturation value is fixed at the maximum of 100 and the brightness value is scaled according to the magnitude for each frequency, ranging from black to the pure hue.</p>
<p>The hue is determined in one of two ways:</p>
<p>If the signal for one base is dominant (&gt; 50% of total for the four channels) the angular coordinate for that base is used. The brightness is calculated using the total signal from all four channels.</p>
<p>If no base has a dominant signal, the weighted average angular coordinate is calculated using the relative contribution from each channel. The brightness is calculated from the total signal from all four channels.</p>
<p>The y-axis labels require at least 40 pixels of left-padding. They will be truncated if less than 40 of padding is specified in the configuration file.</p> <h3>OPTIONS</h3>
<p>The following standard options are accepted:</p>

<pre>  Option      Description                      Default
  ------      -----------                      -------
  -height     Height of glyph                  calculated
  -bump       Whether to bump features         off
</pre>
<p>The following glyph-specific options are also used:</p>

<pre>  -win        window size used to calculate    calculated
              the spectrogram values
</pre> <h2>BUGS</h2>
<p>Please report them.</p> <h2>AUTHOR</h2>
<p>Sheldon McKay &lt;mckays@cshl.org&gt;.</p>
<p>Copyright (c) 2006 Cold Spring Harbor Laboratory</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
