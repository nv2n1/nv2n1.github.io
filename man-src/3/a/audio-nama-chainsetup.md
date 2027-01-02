---
title: "Audio::Nama::ChainSetup(3)"
name: "audio-nama-chainsetup"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audio-nama-chainsetup/"
description: "Audio::Nama::ChainSetup – routines for generating Ecasound chain setup"
---

<p>Audio::Nama::ChainSetup – routines for generating Ecasound chain setup</p> <h3>Overview</h3>
<p>For the Ecasound engine to run, it must be configured into a signal processing network. This configuration is called a &quot;chain setup&quot;. It is a graph comprised of multiple signal processing chains, each of which consists of exactly one input and one output.</p>
<p>When user input requires a change of configuration, Nama generates an new chain setup file. These files are guaranteed to be consistent with the rules of Ecasound's routing language.</p>
<p>After initializing the data structures, Nama iterates over project tracks and buses to create a first-stage graph. This graph is successively transformed as more routing details are added, then each edge of the graph is processed into a pair of IO objects--one for input and one for output--that together constitute an Ecasound chain. With a bit more processing, the configuration is written out as text in the chain setup file.</p> <h3>The Graph and its Transformations</h3>
<p>Generating a chain setup starts with each bus iterating over its member tracks, and connecting them to its mix track. (See man Audio::Nama::Bus.)</p>
<p>In the case of one track belonging to the Main (default) bus, the initial graph would be:</p>

<pre>        soundcard_in -&gt; sax -&gt; Main -&gt; soundcard_out
</pre>
<p>&quot;soundcard_in&quot; and &quot;soundcard_out&quot; will eventually be mapped to the appropriate JACK or ALSA source, depending on whether jackd is running. The Main track hosts the master fader, connects to the main output, and serves as the mix track for the Main bus.</p>
<p>If we've asked to record the input, we automatically get this route:</p>

<pre>        soundcard_in -&gt; sax-rec-file -&gt; wav_out
</pre>
<p>The track 'sax-rec-file' is a temporary clone (slave) of track 'sax' and connects to all the same inputs.</p>
<p>A 'send' (for example, a instrument monitor for the sax player) generates this additional route:</p>

<pre>        sax -&gt; soundcard_out
</pre>
<p>Ecasound requires that we insert a loop device where signals fan out or fan in.</p>

<pre>        soundcard_in -&gt; sax -&gt; sax_out -&gt; Main -&gt; soundcard_out
                               sax_out -&gt; soundcard_out
</pre>
<p>Here 'sax_out' is a loop device. (Note that we prohibit track names matching *_out or *_in.)</p>
<p>Inserts are incorporated by replacing the edge either before or after a track vertex with a network of auxiliary tracks and loop devices. (See man Audio::Nama::Insert.)</p>
<p>Unterminated parts of the network are discarded. Then redundant loop devices are removed from the graph to minimize latency.</p> <h3>Dispatch</h3>
<p>After routing is complete, Nama iterates over the graph's edges, transforming them into pairs of IO objects that become the inputs and outputs of Ecasound chains.</p>
<p>To create an Ecasound chain from</p>

<pre>        Main -&gt; soundcard_out
</pre>
<p>Nama uses 'Main' track attributes to provide data. For example track index (1) serves as the chain_id, and the track's send settings determine the soundcard channel or other destination.</p>
<p>Some edges are without a track at either terminal. For example this auxiliary send:</p>

<pre>        sax_out -&gt; soundcard_out
</pre>
<p>In this case, the track, chain_id and other data can be specified as vertex or edge attributes.</p>
<p>Edge attributes override vertex attributes, which override track attributes. This allows routing to be edited and annotated to behaviors different from what the track wants. When a temporary track is used for recording, for example</p>

<pre>    sax-rec-file  -&gt; wav_out
</pre>
<p>The 'sax-rec-file' vertex is assigned the 'chain_id' attribute 'R3' rather than the track index assigned to 'sax-rec-file'.</p>
