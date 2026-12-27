---

title: "globus_i_ftp_client_handle_t(3)"
name: "globus_i_ftp_client_handle_t"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_i_ftp_client_handle_t/"
description: "globus_i_ftp_client_handle_t – FTP Client handle implementation."
---

<p>globus_i_ftp_client_handle_t – FTP Client handle implementation.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;globus_i_ftp_client.h&gt;</code></pre><h3>Data Fields</h3><p>char magic [24] globus_ftp_client_handle_t * handle struct globus_i_ftp_client_target_s * source char * source_url struct globus_i_ftp_client_target_s * dest char * dest_url globus_i_ftp_client_operation_t op globus_ftp_client_complete_callback_t callback void * callback_arg globus_ftp_client_handle_state_t state globus_priority_q_t stalled_blocks globus_hashtable_t active_blocks int num_active_blocks globus_ftp_control_host_port_t * pasv_address int num_pasv_addresses globus_object_t * err struct globus_i_ftp_client_restart_s * restart_info int notify_in_progress globus_off_t source_size globus_ftp_client_restart_marker_t restart_marker globus_off_t partial_offset globus_off_t partial_end_offset globus_off_t base_offset globus_off_t read_all_biggest_offset globus_abstime_t * modification_time_pointer globus_off_t * size_pointer globus_i_ftp_client_features_t * features_pointer globus_byte_t ** mlst_buffer_pointer int chmod_file_mode char * chgrp_group struct tm utime_time globus_mutex_t mutex char * checksum globus_off_t checksum_offset globus_fifo_t src_op_queue void * user_pointer</p><h2>Detailed Description</h2>
<p>FTP Client handle implementation.</p> <h2>Field Documentation</h2> <h3>globus_hashtable_t globus_i_ftp_client_handle_t::active_blocks</h3>
<p>Hash of data blocks which are currently being processed by the control handle.</p> <h3>globus_off_t globus_i_ftp_client_handle_t::base_offset</h3>
<p>Base offset for a transfer, to be added to all offsets in stream mode</p> <h3><b>globus_ftp_client_complete_callback_t</b> globus_i_ftp_client_handle_t::callback</h3>
<p>Callback to be called once this operation is completed.</p> <h3>void* globus_i_ftp_client_handle_t::callback_arg</h3>
<p>User-supplied parameter to this callback</p> <h3>char* globus_i_ftp_client_handle_t::checksum</h3>
<p>cksm pointer</p> <h3>globus_off_t globus_i_ftp_client_handle_t::checksum_offset</h3>
<p>checksum parameters</p> <h3>char* globus_i_ftp_client_handle_t::chgrp_group</h3>
<p>group name or ID for CHGRP</p> <h3>int globus_i_ftp_client_handle_t::chmod_file_mode</h3>
<p>file mode for CHMOD</p> <h3>struct <b>globus_i_ftp_client_target_s</b>* globus_i_ftp_client_handle_t::dest</h3>
<p>Information about the connection to the destination URL for a put or third-party transfer.</p> <h3>char* globus_i_ftp_client_handle_t::dest_url</h3>
<p>destination URL</p> <h3>globus_object_t* globus_i_ftp_client_handle_t::err</h3>
<p>Error object to pass to the completion callback</p> <h3>globus_i_ftp_client_features_t* globus_i_ftp_client_handle_t::features_pointer</h3>
<p>Pointer to user's features buffer</p> <h3><b>globus_ftp_client_handle_t</b>* globus_i_ftp_client_handle_t::handle</h3>
<p>The user's handle pointer used to initialize this structure</p> <h3>char globus_i_ftp_client_handle_t::magic[24]</h3>
<p>client handle magic number</p> <h3>globus_byte_t** globus_i_ftp_client_handle_t::mlst_buffer_pointer</h3>
<p>Pointer to user's MLST/STAT string buffer</p> <h3>globus_abstime_t* globus_i_ftp_client_handle_t::modification_time_pointer</h3>
<p>Pointer to user's modification time buffer</p> <h3>globus_mutex_t globus_i_ftp_client_handle_t::mutex</h3>
<p>Thread safety</p> <h3>int globus_i_ftp_client_handle_t::notify_in_progress</h3>
<p>Delayed notification information.</p> <h3>int globus_i_ftp_client_handle_t::num_active_blocks</h3>
<p>Number of blocks in the active_blocks hash.</p> <h3>int globus_i_ftp_client_handle_t::num_pasv_addresses</h3>
<p>Number of passive addresses we know about.</p> <h3>globus_i_ftp_client_operation_t globus_i_ftp_client_handle_t::op</h3>
<p>Current operation on this handle</p> <h3>globus_off_t globus_i_ftp_client_handle_t::partial_end_offset</h3>
<p>Partial file transfer ending offset.</p> <h3>globus_off_t globus_i_ftp_client_handle_t::partial_offset</h3>
<p>Partial file transfer starting offset.</p> <h3>globus_ftp_control_host_port_t* globus_i_ftp_client_handle_t::pasv_address</h3>
<p>Address of PASV side of a transfer.</p> <h3>globus_off_t globus_i_ftp_client_handle_t::read_all_biggest_offset</h3>
<p>Offset used to determine what length to return in a read callback in when the read_all attribute is set.</p> <h3>struct <b>globus_i_ftp_client_restart_s</b>* globus_i_ftp_client_handle_t::restart_info</h3>
<p>Restart information.</p> <h3><b>globus_ftp_client_restart_marker_t</b> globus_i_ftp_client_handle_t::restart_marker</h3>
<p>Current information about what has been transferred so far.</p> <h3>globus_off_t* globus_i_ftp_client_handle_t::size_pointer</h3>
<p>Pointer to user's size buffer</p> <h3>struct <b>globus_i_ftp_client_target_s</b>* globus_i_ftp_client_handle_t::source</h3>
<p>Information about the connection to the source URL for a get or third-party transfer.</p> <h3>globus_off_t globus_i_ftp_client_handle_t::source_size</h3>
<p>Size of the file to be downloaded, if known.</p> <h3>char* globus_i_ftp_client_handle_t::source_url</h3>
<p>source URL</p> <h3>globus_fifo_t globus_i_ftp_client_handle_t::src_op_queue</h3>
<p>piplining operation queue</p> <h3>globus_priority_q_t globus_i_ftp_client_handle_t::stalled_blocks</h3>
<p>Priority queue of data blocks which haven't yet been sent to the FTP control library</p> <h3>globus_ftp_client_handle_state_t globus_i_ftp_client_handle_t::state</h3>
<p>Current state of the operation we are processing</p> <h3>void* globus_i_ftp_client_handle_t::user_pointer</h3>
<p>User pointer</p>
<p><b>See also</b></p>
<p><b>globus_ftp_client_handle_set_user_pointer()</b>, globus_ftp_client_handle_get_user_pointer()</p> <h3>struct tm globus_i_ftp_client_handle_t::utime_time</h3>
<p>modification time for UTIME</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_ftp_client from the source code.</p>
