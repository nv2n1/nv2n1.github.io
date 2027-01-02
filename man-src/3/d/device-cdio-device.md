---
title: "Device::Cdio::Device(3)"
name: "device-cdio-device"
section: "3"
letter: "d"
url: "/docs/linux/man/3-device-cdio-device/"
description: "Device::Cdio::Device – Class for disc and device aspects of Cdio."
---

<p>Device::Cdio::Device – Class for disc and device aspects of Cdio.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Device::Cdio::Device;
    $d = Device::Cdio::Device-&gt;new(-driver_id=&gt;$perlcdio::DRIVER_DEVICE);
    $drive_name = $d-&gt;get_device();
    ($i_read_cap, $i_write_cap, $i_misc_cap) =  $d-&gt;get_drive_cap();
    $start_lsn = $d-&gt;get_first_track()-&gt;get_lsn();
    $end_lsn=$d-&gt;get_disc_last_lsn();
    $drc = $d-&gt;audio_play_lsn($start_lsn, $end_lsn);
    ($vendor, $model, $release, $drc) = $d-&gt;get_hwinfo();</code></pre><h2>METHODS</h2> <h3>new</h3>
<pre>  new(source, driver_id, access_mode)-&gt;$device_object
</pre>
<p>Create a new Device object. Either parameter &quot;source&quot;, &quot;driver_id&quot; or &quot;access_mode&quot; can be &quot;undef&quot;. In fact it is probably best to not to give an &quot;access_mode&quot; unless you know what you are doing.</p> <h3>audio_pause</h3>
<pre>  audio_pause()-&gt; $status
</pre>
<p>Pause playing CD through analog output. The device status is returned.</p> <h3>audio_play_lsn</h3>
<pre>  audio_play_lsn(start_lsn, end_lsn)-&gt; $status
</pre>
<p>Playing CD through analog output at the given lsn to the ending lsn The device status is returned.</p> <h3>audio_resume</h3>
<pre>  audio_resume()-&gt; $status
</pre>
<p>Resume playing an audio CD through the analog interface. The device status is returned.</p> <h3>audio_stop</h3>
<pre>  audio_stop()-&gt; $status
</pre>
<p>Stop playing an audio CD through the analog interface. The device status is returned.</p> <h3>close</h3>
<pre>  close()-&gt;bool
</pre>
<p>Free resources associated with cdio. Call this when done using using CD reading/control operations for the current device.</p> <h3>eject_media</h3>
<pre>  eject_media()-&gt;drc
</pre>
<p>Eject media in CD drive if there is a routine to do so. status is returned.</p> <h3>get_arg</h3>
<pre>  get_arg(key)-&gt;string
</pre> <h3>get_device</h3>
<pre>  get_device()-&gt;str
</pre>
<p>Get the default CD device.</p>
<p>If the CD object has an opened CD, return the name of the device used. (In fact this is the same thing as issuing &quot;d-&gt;get_arg(&quot;source&quot;)&quot;).</p>
<p>If we haven't initialized a specific device driver, then find a suitable one and return the default device for that.</p>
<p>In some situations of drivers or OS's we can't find a CD device if there is no media in it and it is possible for this routine to return undef even though there may be a hardware CD-ROM.</p> <h3>get_disc_last_lsn</h3>
<pre>  get_disc_last_lsn(self)-&gt;int
</pre>
<p>Get the LSN of the end of the CD. $perlcdio::INVALID_LSN is returned if there was an error.</p> <h3>get_disc_mode</h3>
<pre>  get_disc_mode() -&gt; str
</pre>
<p>Get disc mode - the kind of CD: CD-DA, CD-ROM mode 1, CD-MIXED, etc. that we've got. The notion of 'CD' is extended a little to include DVD's.</p> <h3>get_drive_cap</h3>
<pre>  get_drive_cap()-&gt;(read_cap, write_cap, misc_cap)
</pre>
<p>Get drive capabilities of device.</p>
<p>In some situations of drivers or OS's we can't find a CD device if there is no media in it. In this situation capabilities will show up as empty even though there is a hardware CD-ROM.</p> <h3>get_drive_cap_dev</h3>
<pre>  get_drive_cap_dev(device=undef)-&gt;(read_cap, write_cap, misc_cap)
</pre>
<p>Get drive capabilities of device.</p>
<p>In some situations of drivers or OS's we can't find a CD device if there is no media in it. In this situation capabilities will show up as empty even though there is a hardware CD-ROM.</p> <h3>get_driver_name</h3>
<pre>  get_driver_name()-&gt; string
</pre>
<p>return a string containing the name of the driver in use. &quot;undef&quot; is returned if there's an error.</p> <h3>get_driver_id</h3>
<pre>  get_driver_id()-&gt; int
</pre> <h3>get_first_track</h3>
<pre>  get_first_track()-&gt;Track
</pre>
<p>return a Track object of the first track. $perlcdio::INVALID_TRACK or $perlcdio::BAD_PARAMETER is returned if there was a problem.</p>
<p>Return the driver id of the driver in use. if object has not been initialized or is None, return $perlcdio::DRIVER_UNKNOWN.</p> <h3>get_hwinfo</h3>
<pre>  get_hwinfo()-&gt;(vendor, model, release, drc)
</pre>
<p>Get the CD-ROM hardware info via a SCSI MMC INQUIRY command. An exception is raised if we had an error.</p> <h3>audio_get_volume</h3>
<pre>    my($arr, $rc) = $dev-&gt;audio_get_volume;
</pre>
<p>Returns the volume settings of device's 4 channels and the device return code. In scalar environmet only the device return code! See perlcdio::driver_errmsg($rc) for return-values meanings when &quot;$rc != 0&quot;.</p> <h3>audio_play_track_index</h3>
<pre>    $drc = $dev-&gt;audio_play_track_index($start_track, $start_index, $end_track, $end_track);
</pre>
<p>Playing CD through analog output at the desired start track and index, to the end track and index. Tracks should be in the valid CD track range 0..99.</p>
<p>Just as a track number is burned into the CD, so is a an index for a track.</p>
<p>See perlcdio::driver_errmsg($drc) for return-values meanings when &quot;$drc != 0&quot;.</p> <h3>audio_set_volume</h3>
<pre>    $drc = $dev-&gt;audio_set_volume($channel1_volume, $channel2_volume,
                                  $channel3_volume, $channel4_volume);
</pre>
<p>Set the volume levels of the channels 1-4. Values from 0-255 are possible. Stereo CDROM devices (which is most of them) use only channels 1 and 2.</p>
<p>Use -1 when the existing value should be kept. See perlcdio::driver_errmsg($drc) for return-values meanings when &quot;$drc != 0&quot;.</p> <h3>get_disk_cdtext, get_track_cdtext</h3>
<pre>    $hash = $dev-&gt;get_disk_cdtext;
    $hash = $dev-&gt;get_cdtext_for_track(track, field);
    $hash = $dev-&gt;get_cdtext_field_for_track(track, field);
    $hash = $dev-&gt;get_cdtext_field_for_track(track, field);
</pre>
<p>Returns a hash reference hash-&gt;{cdtext_field}=&quot;text&quot; if found any cdtext on disk;</p> <h3>get_disk_cdtext_field_for_track</h3>
<pre>    $str = $dev-&gt;get_cdtext_field_for_track($field, $track=0, $cdtext=$self-&gt;{cdtext});
</pre>
<p>Returns the text associated with field $field of track $track of $cdtext if there is any.</p> <h3>cdtext_destroy</h3>
<p>$dev-&gt;<b>cdtext_destroy()</b></p>
<p>Removes CD-TEXT memor resources associated a disc and sets $dev-&gt;{cdtext} to undef.</p>
<p>Use this when you are done accessing with CD-TEXT information.</p>
<p>Note: $def-&gt;<b>close()</b> runs this as part of its operation.</p> <h3>get_cddb_discid</h3>
<pre>    $discid = $dev-&gt;get_cddb_discid;
</pre>
<p>Returns the calculated cddb discid integer. Usually used as hexstring!</p> <h3>audio_get_status</h3>
<pre>    my($hash, $drc) = $dev-&gt;audio_get_status;
</pre>
<p>Returns a hash reference with the audio-subchannel-mmc status values:</p>

<pre>    audio_status : value
    status_text  : audio_status as text
                (INVALID,ERROR,NO_STATUS,UNKNOWN,playing,paused,completed)
    track : track number
    index : index in track
    msf time values as ints minutes, seconds,frames :
        abs_m,abs_s,abs_f  : total disc time played
        rel_m,rel_s,el_f   : track time played
    disk_s  : seconds disk played
    track_s : seconds track played
    address
    control
</pre> <h3>is_tray_open</h3>
<pre>    $dev-&gt;is_tray_open
</pre>
<p>returns true if tray seems open, 0 otherwise.</p> <h3>get_joliet_level</h3>
<pre>  get_joliet_level()-&gt;int
</pre>
<p>Return the Joliet level recognized for cdio. This only makes sense for something that has an ISO-9660 filesystem.</p> <h3>get_last_session</h3>
<pre>  get_last_session(self) -&gt; (track_lsn, drc)
</pre>
<p>Get the LSN of the first track of the last session of on the CD.</p> <h3>get_last_track</h3>
<pre>  get_last_track()-&gt;Track
</pre>
<p>return a Track object of the last track. $perlcdio::INVALID_TRACK or $perlcdio::BAD_PARAMETER is returned if there was a problem.</p> <h3>get_mcn</h3>
<p><b>get_mcn()</b>-&gt;str</p>
<p>Get the media catalog number (MCN) from the CD.</p> <h3>get_media_changed</h3>
<pre>  get_media_changed() -&gt; int
</pre>
<p>Find out if media has changed since the last call. Return 1 if media has changed since last call, 0 if not. A negative number indicates the driver status error.</p> <h3>guess_cd_type</h3>
<p>$hash = $dev-&gt;guess_cd_type($lsn,$track);</p>
<p>Try to determine what kind of CD-image and/or filesystem we have at track $track. First argument is the start lsn of track $track. Returns a hash reference with following keys:</p>

<pre>    cdio_fs_t     (enum cdio_fs_t from libcdio) FIXME: add text
    cdio_fs_cap_t (enum cdio_fs_cap_t from libcdio) FIXME: add text
    joliet_level  If has Joliet extensions, this is the associated level
                    number (i.e. 1, 2, or 3).
    iso_label      32 byte ISO fs label.
    isofs_size     size of ISO fs.
    UDFVerMajor    UDF fs version.
    UDFVerMinor    UDF fs version.
</pre> <h3>get_num_tracks</h3>
<pre>  get_num_tracks()-&gt;int
</pre>
<p>Return the number of tracks on the CD. $perlcdio::INVALID_TRACK is raised on error.</p> <h3>get_track</h3>
<pre>  get_track(track_num)-&gt;track
</pre>
<p>Set a new track object of the current disc for the given track number.</p> <h3>get_track_for_lsn</h3>
<pre>  get_track_for_lsn(LSN)-&gt;Track
</pre>
<p>Find the track which contains LSN. undef is returned if the lsn outside of the CD or if there was some error.</p>
<p>If the LSN is before the pregap of the first track, A track object with a 0 track is returned. Otherwise we return the track that spans the lsn.</p> <h3>have_ATAPI</h3>
<pre>  have_ATAPI()-&gt;bool
</pre>
<p>return 1 if CD-ROM understand ATAPI commands.</p> <h3>lseek</h3>
<pre>  lseek(offset, whence)-&gt;int
</pre>
<p>Reposition read offset. Similar to (if not the same as) libc's <b>fseek()</b></p>
<p>offset is the amount to seek and whence is like corresponding parameter in libc's lseek, e.g. it should be SEEK_SET or SEEK_END.</p>
<p>the offset is returned or -1 on error.</p> <h3>open</h3>
<pre>  open(source=undef, driver_id=$libcdio::DRIVER_UNKNOWN,
       access_mode=undef)-&gt;$cdio_obj
</pre>
<p>Sets up to read from place specified by source, driver_id and access mode. This should be called before using any other routine except those that act on a CD-ROM drive by name. It is implicitly called when a new is done specifying a source or driver id.</p>
<p>If &quot;undef&quot; is given as the source, we'll use the default driver device. If &quot;undef&quot; is given as the driver_id, we'll find a suitable device driver. Device is opened so that subsequent operations can be performed.</p> <h3>read</h3>
<pre>  read(size)-&gt;(size, data)
</pre>
<p>Reads the next size bytes. Similar to (if not the same as) libc's <b>read()</b></p>
<p>The number of bytes read and the data is returned.</p> <h3>read_data_blocks</h3>
<pre>  read_data_blocks(lsn, blocks=1)-&gt;($data, $size, $drc)
</pre>
<p>Reads a number of data sectors (AKA blocks).</p>
<p>lsn is sector to read, blocks is the number of bytes.</p>
<p>The size of the data will be a multiple of $perlcdio::ISO_BLOCKSIZE.</p>
<p>The number of data, size of the data, and the return code status is returned in an array context. In a scalar context just the data is returned. &quot;undef&quot; is returned as the data on error.</p> <h3>read_sectors</h3>
<pre>  read_sectors($lsn, $read_mode, $blocks=1)-&gt;($data, $size, $drc)
  read_sectors($lsn, $read_mode, $blocks=1)-&gt;$data
</pre>
<p>Reads a number of sectors (AKA blocks).</p>
<p>lsn is sector to read, bytes is the number of bytes.</p>
<p>If read_mode is $perlcdio::MODE_AUDIO, the return data size will be a multiple of $perlcdio::CDIO_FRAMESIZE_RAW i_blocks bytes.</p>
<p>If read_mode is $perlcdio::MODE_DATA, data will be a multiple of $perlcdio::ISO_BLOCKSIZE, $perlcdio::M1RAW_SECTOR_SIZE or $perlcdio::M2F2_SECTOR_SIZE bytes depending on what mode the data is in.</p>
<p>If read_mode is $perlcdio::MODE_M2F1, data will be a multiple of $perlcdio::M2RAW_SECTOR_SIZE bytes.</p>
<p>If read_mode is $perlcdio::MODE_M2F2, the return data size will be a multiple of $perlcdio::CD_FRAMESIZE bytes.</p>
<p>The number of data, size of the data, and the return code status is returned in an array context. In a scalar context just the data is returned. undef is returned as the data on error.</p> <h3>set_blocksize</h3>
<pre>  set_blocksize(blocksize) -&gt; $status
</pre>
<p>Set the blocksize for subsequent reads. The operation status code is returned.</p> <h3>set_speed</h3>
<pre>  set_speed(speed)-&gt;drc
</pre>
<p>The operation status code is returned.</p> <h3>read_pvd</h3>
<p>$pvd = $dev-&gt;read_pvd;</p>
<p>Reads and returns the ISO-9660 Primary Volume Descriptor (PVD) from the disk. You can use perliso9660::get_pvd_type($pvd) ... methods to get the values.</p> <h2>SEE ALSO</h2>
<p>Device::Cdio for the top-level module, Device::Cdio::Track for track objects, and Device::Cdio::ISO9660 for working with ISO9660 filesystems.</p>
<p>perlcdio is the lower-level interface to libcdio.</p>
<p>&lt;http://www.gnu.org/software/libcdio&gt; has documentation on libcdio including the a manual and the API via doxygen.</p> <h2>AUTHORS</h2>
<p>Rocky Bernstein</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006, 2008, 2017 Rocky Bernstein &lt;rocky@cpan.org&gt;</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see The GNU General Public License &lt;http://www.gnu.org/licenses/#GPL&gt;.</p>
