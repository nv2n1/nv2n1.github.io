---
title: "Media::Convert::Asset::ProfileFactory(3)"
name: "media-convert-asset-profilefactory"
section: "3"
letter: "m"
url: "/docs/linux/man/3-media-convert-asset-profilefactory/"
description: "Media::Convert::Asset::ProfileFactory – Create an output profile from an input video."
---

<p>Media::Convert::Asset::ProfileFactory – Create an output profile from an input video.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Media::Convert::Asset;
    use Media::Convert::Pipe;
    use Media::Convert::Asset::ProfileFactory;
    package Media::Convert::Asset::Profile::myprofile;
    use Moose;
    extends Media::Convert::Asset::Profile::webm;
    has '+audio_samplerate' =&gt; (
        builder =&gt; '_probe_my_audiorate',
    );
    has '+audio_codec' =&gt; (
        default =&gt; 'vorbis',
    );
    sub _probe_exten {
        return 'my.webm',
    }
    sub _probe_my_audiorate {
        my $self = shift;
        return $self-&gt;reference-&gt;audio_samplerate / 2;
    }
    no Moose;
    package main;
    my $input = Media::Convert::Asset-&gt;new(url =&gt; "foo.mp4");
    my $profile = Media::Convert::Asset::ProfileFactory-&gt;create("myprofile", $input);
    my $output = Media::Convert::Asset-&gt;new(url =&gt; "foo." . $profile-&gt;exten, reference =&gt; $profile);
    Media::Convert::Pipe-&gt;new(inputs =&gt; [$input], output =&gt; $output)-&gt;run();
    # Or using an ad-hoc profile:
    $profile = Media::Convert::Asset::ProfileFactory-&gt;create("extraprofile", $input,
        {
                extraprofile =&gt; {
                        parent =&gt; "webm",
                        settings =&gt; { audio_codec =&gt; "vorbis", quality =&gt; 10 },
                }
        });
    # After this, using the profile happens exactly the same way.</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Media::Convert::Asset::Profile::Base&quot; is a subclass of Media::Convert::Asset, but with a number of the probing methods overridden so that they return values that are not in line with the reference of the given video.</p>
<p>The &quot;Media::Convert::Asset::ProfileFactory&quot;'s &quot;create&quot; method is a simple helper to:</p>
<ul> <li>ensure that the relevant &quot;Media::Convert::Asset::Profile::<i>profile</i>&quot; module has been loaded (the module for the &quot;parent&quot; attribute of the ad-hoc profile, if one is chosen)</li> <li>create a Media::Convert::Asset subclass of the right type, with reference set to the passed input &quot;Media::Convert::Asset&quot; object.</li> <li>if an ad-hoc profile was selected, ensure that the relevant attributes of the resulting object are set to the values in the &quot;settings&quot; key of the ad-hoc profile's settings</li>
</ul> <h2>CREATING NEW PROFILES</h2>
<p>It is possible to create a new profile by extending an existing one. The &quot;myprofile&quot; profile in the above example demonstrates how to do so. Any property that is known by Media::Convert::Asset can be overridden in the manner given.</p>
<p>Alternatively, one can create new profiles in the ad-hoc manner. This is easier, since it only requires an extra parameter be passed to the &quot;create&quot; function; however, profiles created in this manner can only hardcode values, and cannot vary any parameters based on the input file. To create a profile that can do so, when the new profile just changes a minor detail of an existing profile, extend that profile and change the detail which you want to change. To create a new profile from scratch, extend the &quot;Base&quot; profile (see below).</p> <h2>PRE-EXISTING PROFILES</h2>
<p>The following profiles are defined by &quot;Media::Convert::Asset::ProfileFactory&quot;:</p> <h3>Base</h3>
<p>This profile serves as a base class for the other profiles. It should not be used directly.</p>
<p>It adds the extension, and defaults the pixel format to yuv420p.</p> <h3>vp9</h3>
<p>Produces a video in WebM/VP9 format, using the quality/bitrate settings recommended by Google on &lt;https://developers.google.com/media/vp9/&gt;, and with OPUS audio. Produces files with the &quot;vp9.webm&quot; extension.</p>
<p>Audio settings are hardcoded to 48KHz sampling rate, 128k bits per second.</p> <h3>vp8</h3>
<p>Produces a video in WebM/VP8 format. Since no similar recommendations for VP8 exist as do for VP9, no explicit quality or bitrate settings are configured in this profile. The libvpx video codec is selected, and the libvorbis one for audio.</p>
<p>The audio bitrate is explicitly left to ffmpeg defaults; the extension is set to &quot;vp8.webm&quot;</p> <h3>webm</h3>
<p>This profile subclasses from the &quot;vp9&quot; profile, and only changes the extension to plain &quot;webm&quot; instead of &quot;vp9.webm&quot;.</p>
<p>Note that future versions of this class may switch to subclassing from the AV1 profile rather than the VP9 profile, although this will not happen before AV1 encoding can be done at reasonable speeds by Media::Convert.</p> <h3>vp8_lq</h3>
<p>This profile subclasses from the &quot;vp8&quot; profile. The extension is set to &quot;lq.webm&quot;. In addition to the changes made by the &quot;vp8&quot; profile, this profile also rescales the video to a fraction of the original; that is, the height and width of the video are both divided by 4.</p> <h2>SEE ALSO</h2>
<p>Media::Convert::Asset, Media::Convert::Profile::mp4, Media::Convert::Profile::mpeg2, Media::Convert::Profile::copy</p>
