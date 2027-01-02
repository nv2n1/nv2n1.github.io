---
title: "Audio::Wav::Write(3)"
name: "audio-wav-write"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audio-wav-write/"
description: "Audio::Wav::Write – Module for writing Microsoft WAV files."
---

<p>Audio::Wav::Write – Module for writing Microsoft WAV files.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Audio::Wav;
    my $wav = new Audio::Wav;
    my $sample_rate = 44100;
    my $bits_sample = 16;
    my $details = {
        'bits_sample'   =&gt; $bits_sample,
        'sample_rate'   =&gt; $sample_rate,
        'channels'      =&gt; 1,
        # if you'd like this module not to use a write cache, uncomment the next line
        #'no_cache'     =&gt; 1,
    };
    my $write = $wav -&gt; write( 'testout.wav', $details );
    &amp;add_sine( 200, 1 );
    sub add_sine {
        my $hz = shift;
        my $length = shift;
        my $pi = ( 22 / 7 ) * 2;
        $length *= $sample_rate;
        my $max_no =  ( 2 ** $bits_sample ) / 2 - 1;
        for my $pos ( 0 .. $length ) {
            $time = $pos / $sample_rate;
            $time *= $hz;
            my $val = sin $pi * $time;
            my $samp = $val * $max_no;
            $write -&gt; write( $samp );
        }
    }
    $write -&gt; finish();</code></pre><h2>DESCRIPTION</h2>
<p>Currently only writes to a file.</p> <h2>SEE ALSO</h2>
<p>Audio::Wav</p>
<p>Audio::Wav::Read</p> <h2>NOTES</h2>
<p>This module shouldn't be used directly, a blessed object can be returned from Audio::Wav.</p> <h2>METHODS</h2> <h3>finish</h3>
<p>Finishes off &amp; closes the current wav file.</p>

<pre>    $write -&gt; finish();
</pre> <h3>add_cue</h3>
<p>Adds a cue point to the wav file. If $sample is undefined then the position will be the current position (end of all data written so far).</p>

<pre>    # $byte_offset for 01 compatibility mode
    $write -&gt; add_cue( $sample, &quot;label&quot;, &quot;note&quot;  );
</pre> <h3>set_sampler_info</h3>
<p>All parameters are optional.</p>

<pre>    my %info = (
        'midi_pitch_fraction' =&gt; 0,
        'smpte_format'        =&gt; 0,
        'smpte_offset'        =&gt; 0,
        'product'             =&gt; 0,
        'sample_period'       =&gt; 0,
        'manufacturer'        =&gt; 0,
        'sample_data'         =&gt; 0,
        'midi_unity_note'     =&gt; 65,
    );
    $write -&gt; set_sampler_info( %info );
</pre> <h3>add_sampler_loop</h3>
<p>All parameters are optional except start &amp; end.</p>

<pre>    my $length = $read -&gt; length_samples();
    my( $third, $twothirds ) = map int( $length / $_ ), ( 3, 1.5 );
    my %loop = (
        'start'                 =&gt; $third,
        'end'                   =&gt; $twothirds,
        'fraction'              =&gt; 0,
        'type'                  =&gt; 0,
    );
    $write -&gt; add_sampler_loop( %loop );
</pre> <h3>add_display</h3> <h3>set_info</h3>
<p>Sets information to be contained in the wav file.</p>

<pre>    $write -&gt; set_info( 'artist' =&gt; 'Nightmares on Wax', 'name' =&gt; 'Mission Venice' );
</pre> <h3>file_name</h3>
<p>Returns the current filename.</p>

<pre>    my $file = $write -&gt; file_name();
</pre> <h3>write</h3>
<p>Adds a sample to the current file.</p>

<pre>    $write -&gt; write( @sample_channels );
</pre>
<p>Each element in @sample_channels should be in the range of;</p>

<pre>    where $samp_max = ( 2 ** bits_per_sample ) / 2
    -$samp_max to +$samp_max
</pre> <h3>write_raw</h3>
<p>Adds some pre-packed data to the current file.</p>

<pre>    $write -&gt; write_raw( $data, $data_length );
</pre>
<p>Where;</p>

<pre>    $data is the packed data
    $data_length (optional) is the length in bytes of the data
</pre> <h3>write_raw_samples</h3>
<p>Adds some pre-packed data to the current file, returns number of samples written.</p>

<pre>    $write -&gt; write_raw_samples( $data, $data_length );
</pre>
<p>Where;</p>

<pre>    $data is the packed data
    $data_length (optional) is the length in bytes of the data
</pre> <h2>AUTHORS</h2>
<pre>    Nick Peskett (see http://www.peskett.co.uk/ for contact details).
    Kurt George Gjerde &lt;kurt.gjerde@media.uib.no&gt;. (0.02-0.03)
</pre>
