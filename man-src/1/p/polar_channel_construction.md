---
title: "polar_channel_construction(1)"
name: "polar_channel_construction"
section: "1"
letter: "p"
url: "/docs/linux/man/1-polar_channel_construction/"
description: "polar_channel_construction – Gnu Radio Polar Configurator"
---

<p>polar_channel_construction – Gnu Radio Polar Configurator</p> <h2>DESCRIPTION</h2>
<p>POLAR code channel construction.</p> <h2>Channel Construction</h2>
<p><b>polar_channel_construction</b> exposes functionality to calculate polar channels for different sizes. It may be used to calculate Bhattacharyya parameters once and store them in a file in '~/.gnuradio/polar'. Frozen bit positions are recalculated on every run.</p>
<p><b>polar_channel_construction</b> provides a command-line interface for all the channel construction code. These features are also accessible via the Polar Configurator block in GRC.</p> <h2>BEC</h2>
<p>BEC channel construction can be calculated explicitly because the BEC represents a special case which simplifies the task. All functionality regarding this channel is located in 'channel_construction_bec'.</p> <h2>AWGN</h2>
<p>In general channel construction for polar codes is a very time consuming task. Tal and Vardy proposed a quantization algorithm for channel construction which makes it feasible. The corresponding implementation is located in 'channel_construction_awgn'. It should be noted that this more of a baseline implementation which lacks all the advanced features the original implementation provides. However, simulations show that BEC channel construction with a design-SNR of 0.0dB yields similar performance and should be preferred here.</p>
 <h2>SEE ALSO</h2>
<p>gnuradio-companion(1)</p>
