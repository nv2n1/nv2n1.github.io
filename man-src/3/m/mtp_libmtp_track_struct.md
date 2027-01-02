---
title: "mtp_LIBMTP_track_struct(3)"
name: "mtp_libmtp_track_struct"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtp_libmtp_track_struct/"
description: "libmtp –"
---

<p>libmtp –</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmtp.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t item_id uint32_t parent_id uint32_t storage_id char * title char * artist char * composer char * genre char * album char * date char * filename uint16_t tracknumber uint32_t duration uint32_t samplerate uint16_t nochannels uint32_t wavecodec uint32_t bitrate uint16_t bitratetype uint16_t rating uint32_t usecount uint64_t filesize time_t modificationdate LIBMTP_filetype_t filetype LIBMTP_track_t * next</p><h2>Detailed Description</h2>
<p>MTP track struct</p> <h2>Field Documentation</h2> <h3>char* LIBMTP_track_struct::album</h3>
<p>Album name for track</p>
<p><b>Examples</b> <br/> <b>tracks.c</b>.</p>
<p>Referenced by <b>LIBMTP_destroy_track_t()</b>, and <b>LIBMTP_Update_Track_Metadata()</b>.</p> <h3>char* LIBMTP_track_struct::artist</h3>
<p>Name of recording artist</p>
<p><b>Examples</b> <br/> <b>getplaylist.c</b>, <b>playlists.c</b>, and <b>tracks.c</b>.</p>
<p>Referenced by <b>LIBMTP_destroy_track_t()</b>, and <b>LIBMTP_Update_Track_Metadata()</b>.</p> <h3>uint32_t LIBMTP_track_struct::bitrate</h3>
<p>(Average) bitrate for this file min=1 max=0x16e360</p>
<p><b>Examples</b> <br/> <b>tracks.c</b>.</p>
<p>Referenced by <b>LIBMTP_Update_Track_Metadata()</b>.</p> <h3>uint16_t LIBMTP_track_struct::bitratetype</h3>
<p>0 = unused, 1 = constant, 2 = VBR, 3 = free</p>
<p><b>Examples</b> <br/> <b>tracks.c</b>.</p>
<p>Referenced by <b>LIBMTP_Update_Track_Metadata()</b>.</p> <h3>char* LIBMTP_track_struct::composer</h3>
<p>Name of recording composer</p>
<p><b>Examples</b> <br/> <b>tracks.c</b>.</p>
<p>Referenced by <b>LIBMTP_destroy_track_t()</b>, and <b>LIBMTP_Update_Track_Metadata()</b>.</p> <h3>char* LIBMTP_track_struct::date</h3>
<p>Date of original recording as a string</p>
<p><b>Examples</b> <br/> <b>tracks.c</b>.</p>
<p>Referenced by <b>LIBMTP_destroy_track_t()</b>, and <b>LIBMTP_Update_Track_Metadata()</b>.</p> <h3>uint32_t LIBMTP_track_struct::duration</h3>
<p>Duration in milliseconds</p>
<p><b>Examples</b> <br/> <b>tracks.c</b>.</p>
<p>Referenced by <b>LIBMTP_Update_Track_Metadata()</b>.</p> <h3>char* LIBMTP_track_struct::filename</h3>
<p>Original filename of this track</p>
<p><b>Examples</b> <br/> <b>tracks.c</b>.</p>
<p>Referenced by <b>LIBMTP_destroy_track_t()</b>, <b>LIBMTP_Get_Tracklisting_With_Callback_For_Storage()</b>, <b>LIBMTP_Get_Trackmetadata()</b>, <b>LIBMTP_Send_Track_From_File_Descriptor()</b>, <b>LIBMTP_Send_Track_From_Handler()</b>, and <b>LIBMTP_Set_Track_Name()</b>.</p> <h3>uint64_t LIBMTP_track_struct::filesize</h3>
<p>Size of track file in bytes</p>
<p><b>Examples</b> <br/> <b>tracks.c</b>.</p>
<p>Referenced by <b>LIBMTP_Get_Tracklisting_With_Callback_For_Storage()</b>, <b>LIBMTP_Get_Trackmetadata()</b>, <b>LIBMTP_Send_Track_From_File_Descriptor()</b>, and <b>LIBMTP_Send_Track_From_Handler()</b>.</p> <h3><b>LIBMTP_filetype_t</b> LIBMTP_track_struct::filetype</h3>
<p>Filetype used for the current track</p>
<p><b>Examples</b> <br/> <b>tracks.c</b>.</p>
<p>Referenced by <b>LIBMTP_Get_Tracklisting_With_Callback_For_Storage()</b>, <b>LIBMTP_Get_Trackmetadata()</b>, <b>LIBMTP_Send_Track_From_File_Descriptor()</b>, <b>LIBMTP_Send_Track_From_Handler()</b>, <b>LIBMTP_Set_Track_Name()</b>, and <b>LIBMTP_Update_Track_Metadata()</b>.</p> <h3>char* LIBMTP_track_struct::genre</h3>
<p>Genre name for track</p>
<p><b>Examples</b> <br/> <b>tracks.c</b>.</p>
<p>Referenced by <b>LIBMTP_destroy_track_t()</b>, and <b>LIBMTP_Update_Track_Metadata()</b>.</p> <h3>uint32_t LIBMTP_track_struct::item_id</h3>
<p>Unique item ID</p>
<p><b>Examples</b> <br/> <b>sendtr.c</b>, and <b>tracks.c</b>.</p>
<p>Referenced by <b>LIBMTP_Get_Tracklisting_With_Callback_For_Storage()</b>, <b>LIBMTP_Get_Trackmetadata()</b>, <b>LIBMTP_Send_Track_From_File_Descriptor()</b>, <b>LIBMTP_Send_Track_From_Handler()</b>, <b>LIBMTP_Set_Track_Name()</b>, and <b>LIBMTP_Update_Track_Metadata()</b>.</p> <h3>time_t LIBMTP_track_struct::modificationdate</h3>
<p>Date of last alteration of the track</p>
<p>Referenced by <b>LIBMTP_Get_Tracklisting_With_Callback_For_Storage()</b>, and <b>LIBMTP_Get_Trackmetadata()</b>.</p> <h3><b>LIBMTP_track_t</b>* LIBMTP_track_struct::next</h3>
<p>Next track in list or NULL if last track</p>
<p>Referenced by <b>LIBMTP_Get_Tracklisting_With_Callback_For_Storage()</b>.</p> <h3>uint16_t LIBMTP_track_struct::nochannels</h3>
<p>Number of channels in this recording 0 = unknown, 1 or 2</p>
<p><b>Examples</b> <br/> <b>tracks.c</b>.</p>
<p>Referenced by <b>LIBMTP_Update_Track_Metadata()</b>.</p> <h3>uint32_t LIBMTP_track_struct::parent_id</h3>
<p>ID of parent folder</p>
<p>Referenced by <b>LIBMTP_Get_Tracklisting_With_Callback_For_Storage()</b>, <b>LIBMTP_Get_Trackmetadata()</b>, <b>LIBMTP_Send_Track_From_File_Descriptor()</b>, and <b>LIBMTP_Send_Track_From_Handler()</b>.</p> <h3>uint16_t LIBMTP_track_struct::rating</h3>
<p>User rating 0-100 (0x00-0x64)</p>
<p><b>Examples</b> <br/> <b>tracks.c</b>.</p>
<p>Referenced by <b>LIBMTP_Update_Track_Metadata()</b>.</p> <h3>uint32_t LIBMTP_track_struct::samplerate</h3>
<p>Sample rate of original file, min 0x1f80 max 0xbb80</p>
<p><b>Examples</b> <br/> <b>tracks.c</b>.</p>
<p>Referenced by <b>LIBMTP_Update_Track_Metadata()</b>.</p> <h3>uint32_t LIBMTP_track_struct::storage_id</h3>
<p>ID of storage holding this track</p>
<p><b>Examples</b> <br/> <b>sendtr.c</b>.</p>
<p>Referenced by <b>LIBMTP_Get_Tracklisting_With_Callback_For_Storage()</b>, <b>LIBMTP_Get_Trackmetadata()</b>, <b>LIBMTP_Send_Track_From_File_Descriptor()</b>, and <b>LIBMTP_Send_Track_From_Handler()</b>.</p> <h3>char* LIBMTP_track_struct::title</h3>
<p>Track title</p>
<p><b>Examples</b> <br/> <b>getplaylist.c</b>, <b>playlists.c</b>, and <b>tracks.c</b>.</p>
<p>Referenced by <b>LIBMTP_destroy_track_t()</b>, and <b>LIBMTP_Update_Track_Metadata()</b>.</p> <h3>uint16_t LIBMTP_track_struct::tracknumber</h3>
<p>Track number (in sequence on recording)</p>
<p><b>Examples</b> <br/> <b>tracks.c</b>.</p>
<p>Referenced by <b>LIBMTP_Update_Track_Metadata()</b>.</p> <h3>uint32_t LIBMTP_track_struct::usecount</h3>
<p>Number of times used/played</p>
<p><b>Examples</b> <br/> <b>tracks.c</b>.</p>
<p>Referenced by <b>LIBMTP_Update_Track_Metadata()</b>.</p> <h3>uint32_t LIBMTP_track_struct::wavecodec</h3>
<p>FourCC wave codec name</p>
<p><b>Examples</b> <br/> <b>tracks.c</b>.</p>
<p>Referenced by <b>LIBMTP_Update_Track_Metadata()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libmtp from the source code.</p>
