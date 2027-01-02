---
title: "SDLx::Music(3)"
name: "sdlx-music"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdlx-music/"
description: "SDLx::Music – A powerful, convenient interface to \"SDL::Mixer::Music\""
---

<p>SDLx::Music – A powerful, convenient interface to &quot;SDL::Mixer::Music&quot;</p> <h2>CATEGORY</h2>
<p>Extension</p> <h2>SYNOPSIS</h2>
<pre><code>        use SDL;
        use SDLx::Music;
        my $music = SDLx::Music-&gt;new;
        #define music data with just a name and file path
        $music-&gt;data(
                fast =&gt; 'music/fast.ogg',
                slow =&gt; 'music/slow.ogg',
                magical =&gt; 'music/magic/cake.ogg',
        );
        #define more the long way with a parameter hash
        $music-&gt;data(
                squelch =&gt; {
                        file    =&gt; 'music/squelch.ogg',
                        loops   =&gt; 3,
                        fade_in =&gt; 0.5,
                        volume  =&gt; 72,
                }
                splurge =&gt; {
                        file     =&gt; 'music/splurge.ogg',
                        finished =&gt; sub { print 'Splurged!' },
                },
        );
        #instead, do it the short way with the help of defaults
        #clobber everything
        $music-&gt;clear;
        #specify the class-wide default for file extension
        SDLx::Music-&gt;default-&gt;ext('.ogg');
        #specify the object-wide default for file directory
        $music-&gt;default-&gt;dir('music/');
        #redefine squelch and splurge
        $music-&gt;data(
                squelch =&gt; {
                        #file defaults to the data name, so the path becomes
                        #'music/squelch.ogg', which is what we wanted
                        loops   =&gt; 3,
                        fade_in =&gt; 0.5,
                        volume  =&gt; 72,
                }
                splurge =&gt; {
                        finished =&gt; sub { print 'Splurged!' },
                },
        );
        #and we can redefine the others like this
        $music-&gt;data_for(
                'fast',
                'slow',
        )-&gt;data(
                magical =&gt; 'magic/cake',
        );
        #get to that named data
        my $splurge = $music-&gt;data('splurge');
        #and add to/modify it without clobbering existing data
        $splurge
                -&gt;volume(55)
                -&gt;file('data/' . $splurge-&gt;file)
        ;
        #play it once, fading in for 2 seconds
        $music-&gt;play($splurge, loops =&gt; 1, fade_in =&gt; 2);
        #(it will be loaded automatically and played with its specified params)
        sleep 5;
        #pause it
        $music-&gt;pause if $music-&gt;playing;
        #load everything else
        $music-&gt;load;
        #resume playing it at a lower volume
        $music-&gt;volume(44);
        $music-&gt;play;
        #get the names for all music
        my @names = keys %{ $music-&gt;data };
        for my $name (@names) {
                #play it in an infinite loop
                $music-&gt;play($name, loops =&gt; 0);
                warn "Cake!" if $music-&gt;playing eq "magical";
                sleep 10;
        }
        #fade out the last song
        $music-&gt;fade_out(5);
        sleep 4;
        die "CAKE!" if $music-&gt;fading-&gt;name eq "magical";
        
        sleep 1;</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a powerful and convenient interface to SDL::Mixer::Music. The main goal was to make music code neater and clearer. Among the things that help this, this class provides class-wide and object-wide defaults and it automatically shares duplicate use of the same files.</p>
<p>The following document is intended for reference. For a more beginner-friendly description of this class, see chapter X of the SDL Perl Manual (when it is written).</p>
<p><b>Please note:</b> do not mix use of this class with SDL::Mixer::Music if you want everything to work right.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        SDLx::Music-&gt;new;
        #Option arguments showing the default parameters
        SDLx::Music-&gt;new( freq =&gt; 44100, format =&gt; SDL::Audio::AUDIO_S16SYS, channels =&gt; 2, chunksize =&gt; 4096);
</pre>
<p>Creates the new music object. Inits audio with a call to SDLx::Mixer::init, if it isn't already (if you want more precise control over what is initialized, make sure you call SDLx::Mixer::init before you call this method). Creates an empty default data object for object-wide defaults. If arguments are supplied, calls &quot;data&quot; with them to set up any initial data objects. Returns the new music object.</p> <h3>data</h3>
<pre>        $music-&gt;data;
        $music-&gt;data( $name );
        $music-&gt;data( $data );
        $music-&gt;data( %args );
</pre>
<p>With no arguments: returns a reference to the data hash. This hash has data names as keys and the associated data objects as values.</p>
<p>With a name: creates the data name if it doesn't already exist. Does this with a call to SDLx::Music::Data-new|SDLx::Music::Data/new&gt; with &quot;name =&quot; $name&gt; and puts that new object in the data hash under the key of $name. Returns the data object for that name.</p>
<p>With a hash of arguments: for each pair, and returns a SDLx::Music::Data. Returns $music.</p> <h3>data_for</h3>
<pre>        $music-&gt;data_for( @names_or_data_objects );
</pre>
<p>Calls &quot;data&quot; repeatedly, passing it one element of the list at a time, to initialise multiple empty names and/or add data objects. Returns $music.</p> <h3>has_data</h3>
<pre>        $music-&gt;has_data;
        $music-&gt;has_data( $name );
        $music-&gt;has_data( $data );
</pre>
<p>Without arguments: returns how many data objects the class has.</p>
<p>With a name: returns the data object for $name. If there is no data object for $name it is not created and undef is returned instead.</p>
<p>With a data object: does a (slowish) reverse of the data hash to see if the data object belongs to $music. Returns it or undef.</p> <h3>default</h3>
<pre>        $music-&gt;default;
        SDLx::Music-&gt;default;
</pre>
<p>Returns the default data object belonging to $music (created in &quot;new&quot;), or to the class. See SDLx::Music::Data for information on how defaults work.</p> <h3>load</h3>
<pre>        $music-&gt;load;
        $music-&gt;load( @names_or_data_objects );
        SDLx::Music-&gt;load( @data_objects );
</pre>
<p>Without arguments: for every data object belonging to $music, if the data object doesn't already have a loaded file, loads the file named by dir, file and ext if it hasn't been loaded already. Sets the data object's loaded parameter to this. Two or more objects that use the same file will use the same loaded file. Reference counting is respected, so if two data objects use the same loaded file it will be removed from memory only after both are destroyed. Returns &lt;$music&gt;.</p>
<p>With arguments: does the same, but only for the names or data objects in the list. If there isn't a data object for any name, it will be created.</p> <h3>unload</h3>
<pre>        $music-&gt;unload;
        $music-&gt;unload( @names_or_data_objects );
        SDLx::Music-&gt;unload( @data_objects );
</pre>
<p>Without arguments: clears the loaded parameter for all of the data objects in $music. The loaded file is removed from memory if it loses its last reference to it. Returns &lt;$music&gt;.</p>
<p>With arguments: does the same, but only for the names or data objects in the list. Doesn't create a data object for a name that doesn't exist.</p> <h3>clear</h3>
<pre>        $music-&gt;clear;
        $music-&gt;clear( @names );
</pre>
<p>Without arguments: empties $music's data hash of all of its objects. The objects will be destroyed only if the last reference to them is removed, and no parameters will be cleared if this is not the case. Returns $music.</p>
<p>With arguments: does the same, but only deletes the values of the data hash for the names in the list.</p> <h3>real_clear</h3>
<pre>        $music-&gt;real_clear;
        $music-&gt;real_clear( @names_or_data_objects );
        SDLx::Music-&gt;real_clear( @data_objects );
</pre>
<p>The full, brute force version of &quot;clear&quot;.</p>
<p>Without arguments: empties out the parameters of every data object in $music (including &quot;unload&quot;ing them) and then removes them from the data hash. This may not remove the objects from memory if there are still remaining references to them, but it is the closest thing to it. Returns $music.</p>
<p>With arguments: does the same, but only clears out the names or data objects in the list.</p> <h3>play</h3>
<pre>        $music_or_class-&gt;play;
        $music-&gt;play( $name, $params );
        $music_or_class-&gt;play( $data, %params );
</pre>
<p>Without arguments: resumes any paused music. Returns the object or class.</p>
<p>With arguments: plays the sound found in $music's $name, or in $data (depending on which is specified). &quot;load&quot;s it if it needs to be loaded (which in turn creates the name if it needs to be created). The %params are all optional and, if defined, are used instead of the values returned by the data object's parameter methods. The accepted parameters here are:</p>
<dl> 
<dt>loops</dt> 
<dd>Plays the music file &quot;loops&quot; times. If &quot;loops&quot; is 0, loops it infinitely.</dd> 
<dt>fade_in</dt> 
<dd>Fades the music in for its first &quot;fade_in&quot; milliseconds, if &quot;fade_in&quot; is defined.</dd> 
<dt>vol</dt> 
<dd>Sets the music volume to &quot;vol&quot;.</dd> 
<dt>vol_portion</dt> 
<dd>Multiplies the &quot;vol&quot; by &quot;vol_portion&quot; (values from 0 to 1 are encouraged) before setting the volume.</dd> 
<dt>pos</dt> 
<dd>Sets the music position to &quot;pos&quot; if &quot;pos&quot; is defined.</dd>
</dl>
<p>Returns the object or class.</p> <h3>pause</h3>
<pre>        $music_or_class-&gt;pause;
</pre>
<p>Pauses any playing music. Returns the object or class.</p> <h3>stop</h3>
<pre>        $music_or_class-&gt;stop;
</pre>
<p>Stops any playing music. Returns the object or class.</p> <h3>last_played</h3>
<pre>        my $last_played = $music_or_class-&gt;last_played;
</pre>
<p>Returns the data object that was &quot;play&quot;ed last.</p> <h3>playing</h3>
<pre>        my $playing = $music-&gt;playing;
</pre>
<p>If there is something playing, returns the data object that was &quot;play&quot;ed last. Otherwise, returns undef.</p> <h3>paused</h3>
<p>If there is something paused, returns the data object that was &quot;play&quot;ed last. Otherwise, returns undef.</p> <h3>fading</h3>
<p>If there is something fading, returns the data object that was &quot;play&quot;ed last. Otherwise, returns undef.</p> <h3>volume</h3>
<pre>        my $volume = $music_or_class-&gt;volume;
        $music_or_class-&gt;volume( $volume );
</pre>
<p>Without arguments: returns the current music volume</p>
<p>With arguments: Sets the music volume to $volume. Returns the object or class.</p> <h3>fade_out</h3>
<pre>        $music_or_class-&gt;fade_out( $fade_out );
</pre>
<p>Fades the music out for its next &quot;fade_in&quot; milliseconds. Returns the object or class.</p> <h3>rewind</h3>
<pre>        $music_or_class-&gt;rewind;
</pre>
<p>Rewinds the music to its start. Returns the object or class.</p> <h3>pos</h3>
<pre>        $music_or_class-&gt;pos( $pos );
</pre>
<p>Sets the music position to $pos milliseconds. It does different things for different file types, so see SDL::Mixer::Music::set_music_position for details. Note that this method divides $pos by 1000 to pass it to that function, which uses seconds. Returns the object or class.</p> <h2>SEE ALSO</h2>
<p>SDLx::Music::Data SDLx::Mixer SDL::Mixer::Music SDL::Mixer</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
