---

title: "globus_ftp_client_restart_marker_set_ascii_offset(3)"
name: "globus_ftp_client_restart_marker_set_ascii_offset"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_ftp_client_restart_marker_set_ascii_offset/"
description: "globus_ftp_client_restart_marker – Restart Markers"
---

<p>globus_ftp_client_restart_marker – Restart Markers</p>
<p> <br/> - Restart Markers.</p>
 <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct globus_ftp_client_restart_stream_t Stream mode restart marker. struct globus_ftp_client_restart_extended_block_t Extended block mode restart marker. union globus_ftp_client_restart_marker_t Restart marker.</p><h3>Enumerations</h3><p>enum globus_ftp_client_restart_type_t</p><h3>Functions</h3><pre><code>globus_result_t globus_ftp_client_restart_marker_init (globus_ftp_client_restart_marker_t *marker)
globus_result_t globus_ftp_client_restart_marker_copy (globus_ftp_client_restart_marker_t *new_marker, globus_ftp_client_restart_marker_t *marker)
globus_result_t globus_ftp_client_restart_marker_destroy (globus_ftp_client_restart_marker_t *marker)
globus_result_t globus_ftp_client_restart_marker_insert_range (globus_ftp_client_restart_marker_t *marker, globus_off_t offset, globus_off_t end_offset)
globus_result_t globus_ftp_client_restart_marker_set_ascii_offset (globus_ftp_client_restart_marker_t *marker, globus_off_t offset, globus_off_t ascii_offset)
globus_result_t globus_ftp_client_restart_marker_set_offset (globus_ftp_client_restart_marker_t *marker, globus_off_t offset)
globus_result_t globus_ftp_client_restart_marker_get_total (globus_ftp_client_restart_marker_t *marker, globus_off_t *total_bytes)
globus_result_t globus_ftp_client_restart_marker_to_string (globus_ftp_client_restart_marker_t *marker, char **marker_string)
globus_result_t globus_ftp_client_restart_marker_from_string (globus_ftp_client_restart_marker_t *marker, const char *marker_string)</code></pre><h2>Detailed Description</h2>
<p>Restart Markers.</p>
<p>FTP Restart Markers</p>

<p>The Globus FTP Client library provides the ability to start a file transfer from a known location into the file. This is accomplished by passing a restart marker to the <b>globus_ftp_client_get()</b>, <b>globus_ftp_client_put()</b>, or <b>globus_ftp_client_third_party_transfer()</b> functions.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>globus_ftp_client_restart_type_t</b></h3>
<p>Restart marker types.</p> <h2>Function Documentation</h2> <h3>globus_result_t globus_ftp_client_restart_marker_copy (<b>globus_ftp_client_restart_marker_t</b> * new_marker, <b>globus_ftp_client_restart_marker_t</b> * marker)</h3>
<p>Create a copy of a restart marker.</p>

<p>This function copies the contents of marker to new_marker.</p>

<p><b>Parameters</b></p>
<p><i>new_marker</i> A pointer to a new restart marker.
<br/>
<i>marker</i> The marker to copy.</p>
<p><b>See also</b></p>
<p><b>globus_ftp_client_restart_marker_init()</b>, <b>globus_ftp_client_restart_marker_destroy()</b></p> <h3>globus_result_t globus_ftp_client_restart_marker_destroy (<b>globus_ftp_client_restart_marker_t</b> * marker)</h3>
<p>Destroy a restart marker.</p>

<p><b>Parameters</b></p>
<p><i>marker</i> Restart marker. This marker must be initialized by either calling <b>globus_ftp_client_restart_marker_init()</b> or <b>globus_ftp_client_restart_marker_copy()</b></p>
<p><b>See also</b></p>
<p><b>globus_ftp_client_restart_marker_t</b>, <b>globus_ftp_client_restart_marker_init()</b>, <b>globus_ftp_client_restart_marker_copy()</b></p> <h3>globus_result_t globus_ftp_client_restart_marker_from_string (<b>globus_ftp_client_restart_marker_t</b> * marker, const char * marker_string)</h3>
<p>Initialize a restart marker from a string.</p>

<p>This function initializes a new restart, <i>marker</i>, based on the <i>marker_string</i> parameter. The string may be either a single offset for a stream-mode restart marker, or a comma-separated list of start-end ranges.</p>

<p><b>Parameters</b></p>
<p><i>marker</i> The restart marker to be initialized.
<br/>
<i>marker_string</i> The string containing a textual representation of a restart marker.</p>
<p><b>See also</b></p>
<p><b>Restart Markers</b></p> <h3>globus_result_t globus_ftp_client_restart_marker_get_total (<b>globus_ftp_client_restart_marker_t</b> * marker, globus_off_t * total_bytes)</h3>
<p>Get total bytes accounted for in restart marker</p>

<p>This function will return the sum of all bytes accounted for in a restart marker. If this restart marker contains a stream offset then this value is the same as the offset (not the ascii offset) that it was set with. If it is a range list, it a sum of all the bytes in the ranges.</p>

<p><b>Parameters</b></p>
<p><i>marker</i> A previously initialized or copied restart marker
<br/>
<i>total_bytes</i> pointer to storage for total bytes in marker</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>Error on NULL marker or total bytes</dd>
</dl> <h3>globus_result_t globus_ftp_client_restart_marker_init (<b>globus_ftp_client_restart_marker_t</b> * marker)</h3>
<p>Initialize a restart marker.</p>

<p><b>Parameters</b></p>
<p><i>marker</i> New restart marker.</p>
<p><b>See also</b></p>
<p><b>globus_ftp_client_restart_marker_t</b>, <b>globus_ftp_client_restart_marker_destroy()</b></p> <h3>globus_result_t globus_ftp_client_restart_marker_insert_range (<b>globus_ftp_client_restart_marker_t</b> * marker, globus_off_t offset, globus_off_t end_offset)</h3>
<p>Insert a range into a restart marker</p>

<p>This function updates a restart marker with a new byte range, suitable for using to restart an extended block mode transfer. Adjacent ranges within the marker will be combined into a single entry in the marker.</p>

<p>The marker must first be initialized by calling <b>globus_ftp_client_restart_marker_init()</b> or <b>globus_ftp_client_restart_marker_copy()</b>.</p>

<p>A marker can only hold a range list or a stream offset. Calling this function after calling <b>globus_ftp_client_restart_marker_set_offset()</b> will result in a marker suitable only for use restarting an extended block mode transfer.</p>

<p><b>Parameters</b></p>
<p><i>marker</i> A restart marker
<br/>
<i>offset</i> The starting offset of the range.
<br/>
<i>end_offset</i> The ending offset of the range.</p>
<p><b>See also</b></p>
<p><b>globus_ftp_client_restart_marker_set_offset()</b> <b>globus_ftp_client_operationattr_set_mode()</b></p> <h3>globus_result_t globus_ftp_client_restart_marker_set_ascii_offset (<b>globus_ftp_client_restart_marker_t</b> * marker, globus_off_t offset, globus_off_t ascii_offset)</h3>
<p>Set the offset for a restart marker.</p>

<p>This function modifies a restart marker to contain a stream offset, suitable for using to restart a steam mode transfer.</p>

<p>The marker must first be initialized by calling <b>globus_ftp_client_restart_marker_init()</b> or <b>globus_ftp_client_restart_marker_copy()</b>.</p>

<p>A marker can only hold a range list or a stream offset. Calling this function after calling <b>globus_ftp_client_restart_marker_insert_range()</b> will delete the ranges associated with the marker, and replace it with a marker suitable only for use restarting a stream mode transfer.</p>

<p>When restarting an ASCII type transfer, use <b>globus_ftp_client_restart_marker_set_ascii_offset()</b> to set both the offset used in the local representation of an ACSII file, and the network representation of the ASCII file. For UNIX systems, the former includes counts newlines as one character towards the file offset, and the latter counts them as 2 characters (CRLF).</p>

<p><b>Parameters</b></p>
<p><i>marker</i> A restart marker
<br/>
<i>offset</i> The local stream offset.
<br/>
<i>ascii_offset</i> The network ascii representation of the offset.</p>
<p><b>See also</b></p>
<p><b>globus_ftp_client_restart_marker_insert_range()</b>, <b>globus_ftp_client_restart_marker_set_offset()</b>, <b>globus_ftp_client_operationattr_set_mode()</b>, <b>globus_ftp_client_operationattr_set_type()</b></p> <h3>globus_result_t globus_ftp_client_restart_marker_set_offset (<b>globus_ftp_client_restart_marker_t</b> * marker, globus_off_t offset)</h3>
<p>Set the offset for a restart marker.</p>

<p>This function modifies a restart marker to contain a stream offset, suitable for using to restart a steam mode transfer.</p>

<p>The marker must first be initialized by calling <b>globus_ftp_client_restart_marker_init()</b> or <b>globus_ftp_client_restart_marker_copy()</b>.</p>

<p>A marker can only hold a range list or a stream offset. Calling this function after calling <b>globus_ftp_client_restart_marker_insert_range()</b> will delete the ranges associated with the marker, and replace it with a marker suitable only for use restarting a stream mode transfer.</p>

<p>When restarting an ASCII type transfer, the offset must take into account the additional carriage return characters added to the data stream.</p>

<p><b>Parameters</b></p>
<p><i>marker</i> A restart marker
<br/>
<i>offset</i> The stream offset</p>
<p><b>See also</b></p>
<p><b>globus_ftp_client_restart_marker_insert_range()</b>, <b>globus_ftp_client_operationattr_set_mode()</b>, <b>globus_ftp_client_operationattr_set_type()</b></p> <h3>globus_result_t globus_ftp_client_restart_marker_to_string (<b>globus_ftp_client_restart_marker_t</b> * marker, char ** marker_string)</h3>
<p>Create a string representation of a restart marker.</p>

<p>This function sets the <i>marker_string</i> parameter to point to a freshly allocated string suitable for sending as an argument to the FTP REST command, or for a later call to <b>globus_ftp_client_restart_marker_from_string()</b>.</p>

<p>The string pointed to by marker_string must be freed by the caller.</p>

<p><b>Parameters</b></p>
<p><i>marker</i> An initialized FTP client restart marker.
<br/>
<i>marker_string</i> A pointer to a char * to be set to a freshly allocated marker string.</p>
<p><b>See also</b></p>
<p><b>Restart Markers</b></p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_ftp_client from the source code.</p>
