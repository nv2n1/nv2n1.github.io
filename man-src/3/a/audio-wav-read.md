---
title: "Audio::Wav::Read(3)"
name: "audio-wav-read"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audio-wav-read/"
description: "Audio::Wav::Read – Module for reading Microsoft WAV files."
---

<p>Audio::Wav::Read – Module for reading Microsoft WAV files.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Audio::Wav;
    my $wav = new Audio::Wav;
    my $read = $wav -&gt; read( 'filename.wav' );
#OR
    my $read = Audio::Wav -&gt; read( 'filename.wav' );
    my $details = $read -&gt; details();</code></pre><h2>DESCRIPTION</h2>
<p>Reads Microsoft Wav files.</p> <h2>SEE ALSO</h2>
<p>Audio::Wav</p>
<p>Audio::Wav::Write</p> <h2>NOTES</h2>
<p>This module shouldn't be used directly, a blessed object can be returned from Audio::Wav.</p> <h2>METHODS</h2> <h3>file_name</h3>
<p>Returns the file name.</p>

<pre>    my $file = $read -&gt; file_name();
</pre> <h3>get_info</h3>
<p>Returns information contained within the wav file.</p>

<pre>    my $info = $read -&gt; get_info();
</pre>
<p>Returns a reference to a hash containing; (for example, a file marked up for use in Audio::Mix)</p>

<pre>    {
        'keywords' =&gt; 'bpm:126 key:a',
        'name'     =&gt; 'Mission Venice',
        'artist'   =&gt; 'Nightmares on Wax'
    };
</pre> <h3>get_cues</h3>
<p>Returns the cuepoints marked within the wav file.</p>

<pre>    my $cues = $read -&gt; get_cues();
</pre>
<p>Returns a reference to a hash containing; (for example, a file marked up for use in Audio::Mix) (position is sample position)</p>

<pre>    {
        1 =&gt; {
            label    =&gt; 'sig',
            position =&gt; 764343,
            note     =&gt; 'first',
        },
        2 =&gt; {
            label    =&gt; 'fade_in',
            position =&gt; 1661774,
            note     =&gt; 'trig',
        },
        3 =&gt; {
            label    =&gt; 'sig',
            position =&gt; 18033735,
            note     =&gt; 'last',
        },
        4 =&gt; {
            label    =&gt; 'fade_out',
            position =&gt; 17145150,
            note     =&gt; 'trig',
        },
        5 =&gt; {
            label    =&gt; 'end',
            position =&gt; 18271676,
        }
    }
</pre> <h3>read_raw</h3>
<p>Reads raw packed bytes from the current audio data position in the file.</p>

<pre>    my $data = $self -&gt; read_raw( $byte_length );
</pre> <h3>read_raw_samples</h3>
<p>Reads raw packed samples from the current audio data position in the file.</p>

<pre>    my $data = $self -&gt; read_raw_samples( $samples );
</pre> <h3>read</h3>
<p>Returns the current audio data position sample across all channels.</p>

<pre>    my @channels = $self -&gt; read();
</pre>
<p>Returns an array of unpacked samples. Each element is a channel i.e ( left, right ). The numbers will be in the range;</p>

<pre>    where $samp_max = ( 2 ** bits_per_sample ) / 2
    -$samp_max to +$samp_max
</pre> <h3>position</h3>
<p>Returns the current audio data position (as byte offset).</p>

<pre>    my $byte_offset = $read -&gt; position();
</pre> <h3>position_samples</h3>
<p>Returns the current audio data position (in samples).</p>

<pre>    my $samples = $read -&gt; position_samples();
</pre> <h3>move_to</h3>
<p>Moves the current audio data position to byte offset.</p>

<pre>    $read -&gt; move_to( $byte_offset );
</pre> <h3>move_to_sample</h3>
<p>Moves the current audio data position to sample offset.</p>

<pre>    $read -&gt; move_to_sample( $sample_offset );
</pre> <h3>length</h3>
<p>Returns the number of bytes of audio data in the file.</p>

<pre>    my $audio_bytes = $read -&gt; length();
</pre> <h3>length_samples</h3>
<p>Returns the number of samples of audio data in the file.</p>

<pre>    my $audio_samples = $read -&gt; length_samples();
</pre> <h3>length_seconds</h3>
<p>Returns the number of seconds of audio data in the file.</p>

<pre>    my $audio_seconds = $read -&gt; length_seconds();
</pre> <h3>details</h3>
<p>Returns a reference to a hash of lots of details about the file. Too many to list here, try it with Data::Dumper.....</p>

<pre>    use Data::Dumper;
    my $details = $read -&gt; details();
    print Data::Dumper-&gt;Dump([ $details ]);
</pre> <h3>reread_length</h3>
<p>Rereads the length of the file in case it is being written to as we are reading it.</p>

<pre>    my $new_data_length = $read -&gt; reread_length();
</pre> <h2>AUTHORS</h2>
<pre>    Nick Peskett (see http://www.peskett.co.uk/ for contact details).
    Brian Szymanski &lt;ski-cpan@allafrica.com&gt; (0.07-0.14)
    Wolfram humann (pureperl 24 and 32 bit read support in 0.09)
    Kurt George Gjerde &lt;kurt.gjerde@media.uib.no&gt;. (0.02-0.03)
</pre>
