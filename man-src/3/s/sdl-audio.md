---
title: "SDL::Audio(3)"
name: "sdl-audio"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-audio/"
description: "SDL::Audio – SDL Bindings for Audio"
---

<p>SDL::Audio – SDL Bindings for Audio</p> <h2>CATEGORY</h2>
<p>Core, Audio</p> <h2>CONSTANTS</h2>
<p>The constants are exported by default. You can avoid this by doing:</p>

<pre> use SDL::Audio ();
</pre>
<p>and access them directly:</p>

<pre> SDL::Audio::AUDIO_S16SYS;
</pre>
<p>or by choosing the export tags below:</p>
<p>Export tag: ':format'</p>

<pre> AUDIO_U8
 AUDIO_S8
 AUDIO_U16LSB
 AUDIO_S16LSB
 AUDIO_U16MSB
 AUDIO_S16MSB
 AUDIO_U16
 AUDIO_S16 
 AUDIO_U16SYS
 AUDIO_S16SYS
</pre>
<p>Export tag: ':status'</p>

<pre> SDL_AUDIO_STOPPED
 SDL_AUDIO_PLAYING
 SDL_AUDIO_PAUSED
</pre> <h2>METHODS</h2> <h3>open</h3>
<pre>  use SDL;
  use SDL::Audio;
  
  SDL::init(SDL_INIT_AUDIO);
  my $desired = SDL::AudioSpec-&gt;new();
  
  my $obtained;
  SDL::Audio::open( $desired, $obtained );
  
  # $obtained-&gt;... (A new SDL::AudioSpec now);
</pre>
<p>This function opens the audio device with the desired parameters, and returns 0 if successful, placing the actual hardware parameters in the structure pointed to by obtained. If obtained is NULL, the audio data passed to the callback function will be guaranteed to be in the requested format, and will be automatically converted to the hardware audio format if necessary. This function returns -1 if it failed to open the audio device, or couldn't set up the audio thread.</p>
<p>To open the audio device a desired SDL::AudioSpec must be created.</p>

<pre>  my $desired = SDL::AudioSpec-&gt;new();
</pre>
<p>You must then fill this structure with your desired audio specifications.</p>
<dl> 
<dt>The desired audio frequency in samples-per-second.</dt> 
<dd> <pre>    $desired-&gt;freq
    </pre> </dd> 
<dt>The desired audio format. See SDL::AudioSpec</dt> 
<dd> <pre>    $desired-&gt;format
    </pre> </dd> 
<dt>The desired channels (1 for mono, 2 for stereo, 4 for surround, 6 for surround with center and lfe).</dt> 
<dd> <pre>    $desired-&gt;channels
    </pre> </dd> 
<dt>The desired size of the audio buffer in samples. This number should be a power of two, and may be adjusted by the audio driver to a value more suitable for the hardware. Good values seem to range between 512 and 8192 inclusive, depending on the application and CPU speed. Smaller values yield faster response time, but can lead to underflow if the application is doing heavy processing and cannot fill the audio buffer in time. A stereo sample consists of both right and left channels in LR ordering. Note that the number of samples is directly related to time by the following formula: ms = (samples*1000)/freq</dt> 
<dd> <pre>    $desired-&gt;samples
    </pre> </dd> 
<dt>This should be set to a function that will be called when the audio device is ready for more data. It is passed a pointer to the audio buffer, and the length in bytes of the audio buffer. This function usually runs in a separate thread, and so you should protect data structures that it accesses by calling SDL::Audio::lock and SDL::Audio::unlock in your code.</dt> 
<dd>THIS IS NOT READY YET  <pre>    $desired-&gt;callback
    my $callback = sub{ my ($userdata, $stream, $len) = @_;  };
    $userdata is a reference stored in the userdata field of the SDL::AudioSpec. 
    $stream is a pointer to the audio buffer you want to fill with information and $len is the length of the audio buffer in bytes.
    $desired-&gt;userdata
    This pointer is passed as the first parameter to the callback function.
    </pre> </dd>
</dl>
<p>SDL::Audio::open reads these fields from the desired SDL::AudioSpec structure passed to the function and attempts to find an audio configuration matching your desired. As mentioned above, if the obtained parameter is NULL then SDL with convert from your desired audio settings to the hardware settings as it plays.</p>
<p>If obtained is NULL then the desired SDL::AudioSpec is your working specification, otherwise the obtained SDL::AudioSpec becomes the working specification and the desired specification can be deleted. The data in the working specification is used when building SDL::AudioCVT's for converting loaded data to the hardware format.</p>
<p>SDL::Audio::open calculates the size and silence fields for both the $desired and $obtained specifications. The size field stores the total size of the audio buffer in bytes, while the silence stores the value used to represent silence in the audio buffer</p>
<p>The audio device starts out playing silence when it's opened, and should be enabled for playing by calling <b>SDL::Audio::pause</b>(0) when you are ready for your audio callback function to be called. Since the audio driver may modify the requested size of the audio buffer, you should allocate any local mixing buffers after you open the audio device.</p> <h3>pause</h3>
<pre> pause( $bool )
</pre>
<p>This function pauses and unpauses the audio callback processing. It should be called with &quot;$bool = 0&quot; after opening the audio device to start playing sound. This is so you can safely initialize data for your callback function after opening the audio device. Silence will be written to the audio device during the pause.</p> <h3>get_status</h3>
<pre> int get_status();
</pre>
<p>Returns either &quot;SDL_AUDIO_STOPPED&quot;, &quot;SDL_AUDIO_PLAYING&quot; or &quot;SDL_AUDIO_PAUSED&quot; depending on the current audio state.</p> <h3>load_wav</h3>
<pre> SDL::AudioSpec load_wav( $filename, $spec );
</pre>
<p>This function loads a WAVE file into memory.</p>
<p>If this function succeeds, it returns the given &quot;SDL::AudioSpec&quot;, filled with the audio data format of the wave data, and sets &quot;buf&quot; to a buffer containing the audio data, and sets &quot;len&quot; to the length of that audio buffer, in bytes. You need to free the audio buffer with &quot;SDL::Audio::free_wav&quot; when you are done with it.</p>
<p>This function returns NULL and sets the SDL error message if the wave file cannot be opened, uses an unknown data format, or is corrupt. Currently raw, MS-ADPCM and IMA-ADPCM WAVE files are supported.</p>
<p>Example:</p>

<pre> use SDL;
 use SDL::Audio;
 use SDL::AudioSpec;
 
 SDL::init(SDL_INIT_AUDIO);
 
 # Converting some WAV data to hardware format
 my $desired  = SDL::AudioSpec-&gt;new();
 my $obtained = SDL::AudioSpec-&gt;new();
 
 # Set desired format
 $desired-&gt;freq(22050);
 $desired-&gt;channels(1);
 $desired-&gt;format(AUDIO_S16);
 $desired-&gt;samples(8192);
 
 # Open the audio device
 if( SDL::Audio::open($desired, $obtained) &lt; 0 )
 {
     printf( STDERR &quot;Couldn't open audio: %s\n&quot;, SDL::get_error() );
     exit(-1);
 }
 
 # Load the test.wav
 my $wav_ref = SDL::Audio::load_wav('../../test/data/sample.wav', $obtained);
 
 unless( $wav_ref )
 {
     warn( &quot;Could not open sample.wav: %s\n&quot;, SDL::get_error() );
     SDL::Audio::close_audio();
     SDL::quit;
     exit(-1);
 }
 
 my ( $wav_spec, $wav_buf, $wav_len ) = @{$wav_ref};
</pre> <h3>free_wav</h3>
<pre> free_wav( $buffer )
</pre>
<p>After a WAVE file has been opened with &quot;load_wav&quot; its data can eventually be freed with &quot;free_wav&quot;. &quot;buffer&quot; is the buffer created by &quot;load_wav&quot;.</p> <h3>convert</h3>
<pre> SDL::Audio-&gt;convert( cvt, data, len )
</pre>
<p>Converts audio data to a desired audio format.</p>
<p>&quot;convert&quot; takes as first parameter &quot;cvt&quot;, which was previously initialized. Initializing a &quot;SDL::AudioCVT&quot; is a two step process. First of all, the structure must be created via &quot;SDL::AudioCVT-&gt;build&quot; along with source and destination format parameters. Secondly, the &quot;data&quot; and &quot;len&quot; fields must be setup. &quot;data&quot; should point to the audio data buffer being source and destination at once and &quot;len&quot; should be set to the buffer length in bytes. Remember, the length of the buffer pointed to by buf should be &quot;len*len_mult&quot; bytes in length.</p>
<p>Once the &quot;SDL::AudioCVT&quot; structure is initialized, we can pass it to &quot;convert&quot;, which will convert the audio data pointed to by &quot;data&quot;. If &quot;convert&quot; fails &quot;undef&quot; is returned, otherwise the converted &quot;SDL::AudioCVT&quot; structure.</p>
<p>If the conversion completed successfully then the converted audio data can be read from &quot;cvt-&gt;buf&quot;. The amount of valid, converted, audio data in the buffer is equal to &quot;cvt-&gt;len*cvt-&gt;len_ratio&quot;.</p>
<p>Example:</p>

<pre> use SDL;
 use SDL::Audio;
 use SDL::AudioSpec;
 use SDL::AudioCVT;
 
 SDL::init(SDL_INIT_AUDIO);
 
 # Converting some WAV data to hardware format
 my $desired  = SDL::AudioSpec-&gt;new();
 my $obtained = SDL::AudioSpec-&gt;new();
 
 # Set desired format
 $desired-&gt;freq(22050);
 $desired-&gt;channels(1);
 $desired-&gt;format(AUDIO_S16);
 $desired-&gt;samples(8192);
 
 # Open the audio device
 if( SDL::Audio::open($desired, $obtained) &lt; 0 )
 {
     printf( STDERR &quot;Couldn't open audio: %s\n&quot;, SDL::get_error() );
     exit(-1);
 }
 
 # Load the test.wav
 my $wav_ref = SDL::Audio::load_wav('../../test/data/sample.wav', $obtained);
 
 unless( $wav_ref )
 {
     warn( &quot;Could not open sample.wav: %s\n&quot;, SDL::get_error() );
     SDL::Audio::close_audio();
     SDL::quit;
     exit(-1);
 }
 
 my ( $wav_spec, $wav_buf, $wav_len ) = @{$wav_ref};
 
 # Build AudioCVT
 my $wav_cvt = SDL::AudioCVT-&gt;build( $wav_spec-&gt;format, $wav_spec-&gt;channels, $wav_spec-&gt;freq,
                                     $obtained-&gt;format, $obtained-&gt;channels, $obtained-&gt;freq); 
 # Check that the convert was built
 if( $wav_cvt == -1 )
 {
     warn( &quot;Couldn't build converter!\n&quot; );
     SDL::Audio::close();
     SDL::Audio::free_wav($wav_buf);
     SDL::quit();
     exit(-1);
 }
 
 # And now we're ready to convert
 SDL::Audio::convert($wav_cvt, $wav_buf, $wav_len);
 
 # We can free original WAV data now
 SDL::Audio::free_wav($wav_buf);
</pre>
<p><b>TODO</b>: What to do with it? How to use callback? See http://www.libsdl.org/cgi/docwiki.cgi/SDL_ConvertAudio</p> <h3>mix</h3>
<p>Mixes audio data</p>
<p><b>Not implemented yet</b>. See: &lt;http://www.libsdl.org/cgi/docwiki.cgi/SDL_MixAudio&gt;</p> <h3>lock</h3>
<pre> lock();
</pre>
<p>The lock manipulated by these functions protects the callback function. During a &quot;lock&quot; period, you can be guaranteed that the callback function is not running. Do not call this from the callback function or you will cause deadlock.</p> <h3>unlock</h3>
<pre> unlock();
</pre>
<p>Unlocks a previous &quot;lock&quot; call.</p> <h3>close</h3>
<pre> close();
</pre>
<p>Shuts down audio processing and closes the audio device.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p>
