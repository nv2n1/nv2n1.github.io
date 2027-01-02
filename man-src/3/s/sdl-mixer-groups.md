---
title: "SDL::Mixer::Groups(3)"
name: "sdl-mixer-groups"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-mixer-groups/"
description: "SDL::Mixer::Groups – Audio channel group functions"
---

<p>SDL::Mixer::Groups – Audio channel group functions</p> <h2>CATEGORY</h2>
<p>Mixer</p> <h2>METHODS</h2> <h3>reserve_channels</h3>
<pre> my $reserved = SDL::Mixer::Groups::reserve_channels( $num );
</pre>
<p>$num is the number of channels to reserve from default mixing. Zero removes all reservations.</p>
<p>Reserve $num channels from being used when playing samples when passing in -1 as a channel number to playback functions. The channels are reserved starting from channel 0 to &quot;$num-1&quot;. Passing in zero will unreserve all channels. Normally SDL_mixer starts without any channels reserved.</p>
<p>The following functions are affected by this setting:</p>
<ul> <li>SDL::Mixer::Channels::play_channel</li> <li>SDL::Mixer::Channels::play_channel_timed</li> <li>SDL::Mixer::Channels::fade_in_channel</li> <li>SDL::Mixer::Channels::fade_in_channel_timed</li>
</ul>
<p>Returns: The number of channels reserved. Never fails, but may return less channels than you ask for, depending on the number of channels previously allocated (see SDL::Mixer::Channels::allocate_channels).</p> <h3>group_channel</h3>
<pre> my $grouped = SDL::Mixer::Groups::group_channel( $channel, $group );
</pre>
<p>Add a channel to group id (any positive integer), or reset it's group to the default group by passing (-1).</p>
<p>Returns: <b><a href="/docs/linux/man/1-true/">True</a></b>(1) on success. <b>False</b>(0) is returned when the channel specified is invalid.</p> <h3>group_channels</h3>
<pre> my $grouped = SDL::Mixer::Groups::group_channels( $from_channel, $to_channel, $group );
</pre>
<p>Add a range of channels to group id (any positive integer), or reset their group to the default group by passing (-1).</p>
<p>Returns: The number of affected channels.</p> <h3>group_available</h3>
<pre> my $channel = SDL::Mixer::Groups::group_count( $group );
</pre>
<p>&quot;group_newer&quot; returns the first available channel of this group.</p> <h3>group_count</h3>
<pre> my $channels = SDL::Mixer::Groups::group_count( $group );
</pre>
<p>&quot;group_newer&quot; returns the number of channels in this group.</p> <h3>group_oldest</h3>
<pre> my $channel = SDL::Mixer::Groups::group_oldest( $group );
</pre>
<p>&quot;group_newer&quot; returns the channel number which started to play at first.</p> <h3>group_newer</h3>
<pre> my $channel = SDL::Mixer::Groups::group_newer( $group );
</pre>
<p>&quot;group_newer&quot; returns the channel number which started to play at last.</p> <h3>fade_out_group</h3>
<pre> SDL::Mixer::Groups::fade_out_group( $group, $ms );
</pre>
<p>Fades out the channels by the given group id. The fade-out-time is specified by $ms.</p>
<p>Returns the number of affected channels.</p> <h3>halt_group</h3>
<pre> SDL::Mixer::Groups::hals_group( $group );
</pre>
<p>Halts the channels by the given group id.</p>
<p>Returns 0.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p>
