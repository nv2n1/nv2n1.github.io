---
title: "Mail::MIMEDefang::Utils(3)"
name: "mail-mimedefang-utils"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mimedefang-utils/"
description: "Mail::MIMEDefang::Utils – Support methods used internally or by email filters"
---

<p>Mail::MIMEDefang::Utils – Support methods used internally or by email filters</p> <h2>DESCRIPTION</h2>
<p>Mail::MIMEDefang::Utils are a set of methods that can be called from <i>mimedefang-filter</i> or by other methods.</p> <h2>METHODS</h2>
<dl> 
<dt>time_str</dt> 
<dd>Method that returns a string representing the current time.</dd> 
<dt>hour_str</dt> 
<dd>Method that returns a string representing the current hour.</dd> 
<dt>synthesize_received_header</dt> 
<dd>Method that synthesizes a valid Received: header to reflect re-mailing. Needed by Apache SpamAssassin to correctly parse email messages.</dd> 
<dt>copy_or_link</dt> 
<dd>Method that copies a file if it fails to create an hard link to the original file.</dd> 
<dt>read_results</dt> 
<dd>Method that extracts an array of command, key, values from RESULTS file, needed for regression tests.</dd> 
<dt>re_match</dt> 
<dd>Method that returns 1 if either Content-Disposition.filename or Content-Type.name matches the regexp; 0 otherwise.</dd> 
<dt>re_match_ext</dt> 
<dd>Method that returns 1 if the EXTENSION part of either Content-Disposition.filename or Content-Type.name matches regexp; 0 otherwise.</dd> 
<dt>re_match_in_rar_directory</dt> 
<dd>Method that returns 1 if the EXTENSION part of any file in the rar archive matches regexp. To enable the check $Features{'unrar'} should be enabled.</dd> 
<dt>re_match_in_7zip_directory</dt> 
<dd>Method that returns 1 if the EXTENSION part of any file in the 7zip archive matches regexp. To enable the check $Features{'7zip'} should be enabled.</dd> 
<dt>re_match_in_tgz_directory</dt> 
<dd>Method that returns 1 if the EXTENSION part of any file in the tgz archive matches regexp. To enable the check $Features{'tar'} should be enabled.</dd> 
<dt>re_match_in_zip_directory</dt> 
<dd>Method that returns 1 if the EXTENSION part of any file in the zip archive matches regexp.</dd> 
<dt>md_copy_orig_msg_to_work_dir_as_mbox_file</dt> 
<dd>Method that copies original INPUTMSG file into work directory for virus-scanning as a valid mbox file.</dd> 
<dt>gen_mx_id</dt> 
<dd>Method that generates a random indentifier used by MIMEDefang to create temporary files.</dd>
</dl>
