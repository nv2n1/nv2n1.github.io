---
title: "Audio::Wav(3)"
name: "audio-wav"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audio-wav/"
description: "Audio::Wav – Modules for reading & writing Microsoft WAV files."
---

<p>Audio::Wav – Modules for reading &amp; writing Microsoft WAV files.</p> <h2>SYNOPSIS</h2>
<pre><code>    # copying a file and adding some cue points to the output file
    use Audio::Wav;
    my $wav = new Audio::Wav;
    my $read = $wav -&gt; read( 'input.wav' );
    my $write = $wav -&gt; write( 'output.wav', $read -&gt; details() );
    print "input is ", $read -&gt; length_seconds(), " seconds long\n";
    $write -&gt; set_info( 'software' =&gt; 'Audio::Wav' );
    my $data;
    #read 512 bytes
    while ( defined( $data = $read -&gt; read_raw( 512 ) ) ) {
        $write -&gt; write_raw( $data );
    }
    my $length = $read -&gt; length_samples();
    my( $third, $half, $twothirds ) = map int( $length / $_ ), ( 3, 2, 1.5 );
    my %samp_loop = (
        'start' =&gt; $third,
        'end'   =&gt; $twothirds,
    );
    $write -&gt; add_sampler_loop( %samp_loop );
    $write -&gt; add_cue( $half, "cue label 1", "cue note 1" );
    $write -&gt; finish();
    # splitting a multi-channel file to separate mono files (slowly!);
    use Audio::Wav;
    my $read = $wav -&gt; read( '4ch.wav' );
    my $details = $read -&gt; details();
    my %out_details = map { $_ =&gt; $details -&gt; {$_} } 'bits_sample', 'sample_rate';
    $out_details{channels} = 1;
    my @out_files;
    my $in_channels = $details -&gt; {channels};
    foreach my $channel ( 1 .. $in_channels ) {
        push @out_files, $wav -&gt; write( 'multi_' . $channel . '.wav', \%out_details );
    }
    while ( 1 ) {
        my @channels = $read -&gt; read();
        last unless @channels;
        foreach my $channel_id ( 0 .. $#channels ) {
            $out_files[$channel_id] -&gt; write( $channels[$channel_id] );
        }
    }
    # not entirely necessary as finish is done in DESTROY now (if the file hasn't been finished already).
    foreach my $write ( @out_files ) {
        $write -&gt; finish();
    }</code></pre><h2>NOTES</h2>
<p>All sample positions are now in sample offsets (unless option '.01compatible' is true).</p>
<p>There is now *very* basic support for WAVEFORMATEXTENSIBLE (in fact it only recognises that the file is in this format). The key 'wave-ex' is used in the detail hash to denote this format when reading or writing. I'd like to do more with this, but don't have any hardware or software to test these files, also don't really have any spare time to do the implementation at present.</p>
<p>One day I plan to learn enough C to do the sample reading/ writing in XS, but for the time being it's done using pack/ unpack in Perl and is slow. Working with the raw format doesn't suffer in this way.</p>
<p>It's likely that reading/ writing files with bit-depth greater than 16 won't work properly, I need to look at this at some point.</p> <h2>DESCRIPTION</h2>
<p>These modules provide a method of reading &amp; writing uncompressed Microsoft WAV files.</p> <h2>SEE ALSO</h2>
<pre>    L&lt;Audio::Wav::Read&gt;
    L&lt;Audio::Wav::Write&gt;
</pre> <h2>METHODS</h2> <h3>new</h3>
<p>Returns a blessed Audio::Wav object. All the parameters are optional and default to 0</p>

<pre>    my %options = (
        '.01compatible'   =&gt; 0,
        'oldcooledithack' =&gt; 0,
        'debug'           =&gt; 0,
    );
    my $wav = Audio::Wav -&gt; new( %options );
</pre> <h3>write</h3>
<p>Returns a blessed Audio::Wav::Write object.</p>

<pre>    my $details = {
        'bits_sample'   =&gt; 16,
        'sample_rate'   =&gt; 44100,
        'channels'      =&gt; 2,
    };
    my $write = $wav -&gt; write( 'testout.wav', $details );
    my $write = Audio::Wav -&gt; write( 'testout.wav', $details);
    my $write = Audio::Wav -&gt; write( 'testout.wav', $details, %options );
</pre>
<p>where %options is in the form of arguments for Audio::Wav::Tools.</p>
<p>See Audio::Wav::Write for methods.</p> <h3>read</h3>
<p>Returns a blessed Audio::Wav::Read object.</p>

<pre>    my $read = $wav -&gt; read( 'testin.wav' );
    my $read = Audio::Wav -&gt; read( 'testin.wav' );
    my $read = Audio::Wav -&gt; read( 'testin.wav', %options );
</pre>
<p>where %options is in the form of arguments for Audio::Wav::Tools.</p>
<p>See Audio::Wav::Read for methods.</p> <h3>set_error_handler</h3>
<p>Specifies a subroutine for catching errors. The subroutine should take a hash as input. The keys in the hash are 'filename', 'message' (error message), and 'warning'. If no error handler is set, die and warn will be used.</p>

<pre>    sub myErrorHandler {
        my( %parameters ) = @_;
        if ( $parameters{warning} ) {
            # This is a non-critical warning
            warn &quot;Warning: $parameters{filename}: $parameters{message}\n&quot;;
        } else {
            # Critical error!
            die &quot;ERROR: $parameters{filename}: $parameters{message}\n&quot;;
        }
    }
    $wav -&gt; set_error_handler( \&amp;myErrorHandler );
</pre> <h2>COPYRIGHT</h2>
<pre>    Copyright (c) 2007-2012 Brian Szymanski &lt;brianski@cpan.org&gt;
    Copyright (c) 1998-2006 Nick Peskett &lt;npeskett@cpan.org&gt;
    Copyright (c) 2001 Kurt George Gjerde &lt;KJERDE@cpan.org&gt;
</pre> <h2>AUTHORS</h2>
<pre>    Nick Peskett (see http://www.peskett.co.uk/ for contact details).
    Brian Szymanski &lt;ski-cpan@allafrica.com&gt; (0.07-0.14)
    Wolfram humann (pureperl 24 and 32 bit read support in 0.09)
    Kurt George Gjerde &lt;kurt.gjerde@media.uib.no&gt;. (0.02-0.03)
    see also Changes file
</pre>
