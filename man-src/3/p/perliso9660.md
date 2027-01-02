---
title: "perliso9660(3)"
name: "perliso9660"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perliso9660/"
description: "perliso9660 – lower-level wrapper to libiso9660, the ISO 9660 library of the CD Input and Control package"
---

<p>perliso9660 – lower-level wrapper to libiso9660, the ISO 9660 library of the CD Input and Control package</p> <h2>SYNOPSIS</h2>
<p>This is fairly straight-forward wrapper around the C library libiso9660 Although this is perfectly usable on its own, it is expected that the Object-Oriented interface Device::Cdio::ISO9660 is what most people will want to use.</p><p>There are various constants that are defined here.</p><h2>DESCRIPTION</h2>
<p>Encapsulation is done in two parts. The lower-level Perl interface is called perliso9660 (this file) and is generated via SWIG.</p> <h2>CONSTANTS</h2>
<dl> 
<dt>ISO_BLOCKSIZE</dt> 
<dd>Number of bytes in an ISO 9660 block (2048)</dd> 
<dt>PVD_SECTOR</dt> 
<dd>&quot;Primary Volume Descriptor&quot; sector (16)</dd> 
<dt>EVD_SECTOR</dt> 
<dd>&quot;End Volume Descriptor&quot; sector (17)</dd> 
<dt>LEN_ISONAME</dt> 
<dd>Size in bytes of the filename portion + null byte (31)</dd> 
<dt>MAX_SYSTEM_ID</dt> 
<dd>Maximum number of characters in a system id (32)</dd> 
<dt>MAX_ISONAME</dt> 
<dd>Size in bytes of the filename portion + null byte. (37)</dd> 
<dt>MAX_PREPARER_ID</dt> 
<dd>Maximum number of characters in a preparer id. (128)</dd> 
<dt>MAX_ISOPATHNAME</dt> 
<dd>Maximum number of characters in the entire ISO 9660 filename. (255)</dd> 
<dt>MAX_PUBLISHER_ID</dt> 
<dd>Maximum number of characters in a publisher id.</dd> 
<dt>MAX_APPLICATION_ID</dt> 
<dd>Maximum number of characters in an application id.</dd> 
<dt>MAX_VOLUME_ID</dt> 
<dd>Maximum number of characters in a volume id.</dd> 
<dt>MAX_VOLUMESET_ID</dt> 
<dd>Maximum number of characters in a volume-set id.</dd> 
<dt>STANDARD_ID</dt> 
<dd>String inside frame which identifies an ISO 9660 filesystem. This string is the &quot;id&quot; field of an iso9660_pvd_t or an iso9660_svd_t.</dd> 
<dt>EXTENSION_JOLIET_LEVEL1</dt> 
<dd>Use Joliet Level 1.</dd> 
<dt>EXTENSION_JOLIET_LEVEL2</dt> 
<dd>Use Joliet Level 2.</dd> 
<dt>EXTENSION_JOLIET_LEVEL3</dt> 
<dd>Use Joliet Level 3</dd> 
<dt>EXTENSION_ROCK_RIDGE</dt> 
<dd>Use Rock-Ridge Extensions.</dd> 
<dt>EXTENSION_HIGH_SIERRA</dt> 
<dd>Use High-Sierra Extensions.</dd> 
<dt>EXTENSION_ALL</dt> 
<dd>Use any of the above extensions.</dd> 
<dt>EXTENSION_NONE</dt> 
<dd>Use none of the above extensions.</dd> 
<dt>EXTENSION_JOLIET</dt> 
<dd>Use any Joliet Extension available.</dd>
</dl> <h3>Directory Flags</h3>
<dl> 
<dt>FILE</dt> 
<dd>Not really a flag but the lack of one.</dd> 
<dt>EXISTENCE</dt> 
<dd>Do not make existence known (hidden).</dd> 
<dt>DIRECTORY</dt> 
<dd>This file is a directory.</dd> 
<dt>ASSOCIATED</dt> 
<dd>This file is an associated file</dd> 
<dt>RECORD</dt> 
<dd>Record format is in extended attribute if not set.</dd> 
<dt>PROTECTION</dt> 
<dd>No read/execute permission in extended attribute.</dd> 
<dt>DRESERVED1</dt> 
<dd>Reserved bit 5.</dd> 
<dt>DRESERVED2</dt> 
<dd>Reserved bit 6</dd> 
<dt>MULTIEXTENT</dt> 
<dd>Not the final entry of a multi-extent file.</dd>
</dl> <h3>Volume Descriptor Types</h3>
<dl> 
<dt>VD_BOOT_RECORD</dt> 
<dd>CD is bootable</dd> 
<dt>VD_PRIMARY</dt> 
<dd>Primary Volume descriptor which must be in any ISO-9660</dd> 
<dt>VD_SUPPLEMENTARY</dt> 
<dd>(optional) Supplimentary Volume Descriptor. But used by Joliet, for example.</dd> 
<dt>VD_PARITION</dt> 
<dd>Indicates a partition of a CD.</dd> 
<dt>VD_END</dt> 

</dl> <h3>Flags for strncpy</h3>
<dl> 
<dt>NOCHECK</dt> 
<dd>Enumeration meaning don not check in strncpy_pad.</dd> 
<dt>SEVEN_BIT</dt> 
<dd>Enumeration in strncpy_pad for checking entry has only 7-bit characters.</dd> 
<dt>ACHARS</dt> 
<dd>Enumeration in strncpy_pad for checking entry has only ACHARs.</dd> 
<dt>DCHARS</dt> 
<dd>Enumeration in strncpy_pad for checking entry has only DCHARs.</dd>
</dl> <h2>SUBROUTINES</h2> <h3>Input Output</h3>
<p><i>open_iso</i></p>
<p>Open an ISO 9660 image for reading. Maybe in the future we will have mode. undef is returned on error.</p>
<p><i>open_ext</i></p>
<p>Open an ISO 9660 image for reading allowing various ISO 9660 extensions. Maybe in the future we will have a mode. undef is eturned on error.</p>
<p><i>open_fuzzy</i></p>
<p>Open an ISO 9660 image for reading with some tolerence for positioning of the ISO9660 image. We scan for $perliso9660::ISO_STANDARD_ID and use that to set he eventual offset to adjust by (as long as that is &lt;= i_fuzz).</p>
<p>Maybe in the future we will have a mode. undef is returned on error.</p>
<p>See also open_iso</p>
<p><i>open_fuzzy_ext</i></p>
<p>Open an ISO 9660 image for reading with some tolerence for positioning of the ISO9660 image. We scan for ISO_STANDARD_ID and use that to set the eventual offset to adjust by (as long as that is &lt;= i_fuzz).</p>
<p>Maybe in the future we will have a mode. undef is returned on error.</p>
<p><i>ifs_fuzzy_read_superblock</i></p>
<p>Read the Super block of an ISO 9660 image but determine framesize and datastart and a possible additional offset. Generally here we are not reading an ISO 9660 image but a CD-Image which contains an ISO 9660 filesystem.</p>
<p><i>close</i></p>
<p>Close previously opened ISO 9660 image. 1 is unconditionally returned. If there was an error 0 would be returned.</p>
<p><i>seek_read</i></p>
<p>Seek to a position and then read n bytes. (buffer, size) are is returned.</p>
<p><i>fs_read_pvd</i></p>
<p>Read the Primary Volume Descriptor for a CD. 1 is returned if read, and 0 if there was an error.</p>
<p><i>ifs_read_pvd</i></p>
<p>Read the Primary Volume Descriptor for an ISO 9660 image. 1 is returned if read, and 0 if there was an error.</p>
<p><i>_fs_read_superblock</i></p>
<p>Read the Super block of an ISO 9660 image. This is the Primary Volume Descriptor (PVD) and perhaps a Supplemental Volume Descriptor if (Joliet) extensions are acceptable.</p>
<p><i>ifs_read_superblock</i></p>
<p>Read the Super block of an ISO 9660 image. This is the Primary Volume Descriptor (PVD) and perhaps a Supplemental Volume Descriptor if (Joliet) extensions are acceptable.</p> <h3>Time Conversion</h3>
<p><i>set_dtime</i></p>
<p>Set time in format used in ISO 9660 directory index record from a Unix time structure.</p>
<p><i>set_ltime</i></p>
<p>Set &quot;long&quot; time in format used in ISO 9660 primary volume descriptor from a Unix time structure.</p>
<p><i>get_dtime</i></p>
<p>Get Unix time structure from format use in an ISO 9660 directory index record. Even though tm_wday and tm_yday fields are not explicitly in dtime, they are calculated from the other fields.</p>
<p>If tm is to reflect the localtime, set &quot;use_localtime&quot; 1, otherwise tm will reported in GMT.</p>
<p><i>get_ltime</i></p>
<p>Get &quot;long&quot; time in format used in ISO 9660 primary volume descriptor from a Unix time structure.</p> <h3>Character Classification and String Manipulation</h3>
<p><i>is_dchar</i></p>
<p>Return 1 if c (an int) is a DCHAR - a character that can appear in an an ISO-9600 level 1 directory name. These are the ASCII capital letters A-Z, the digits 0-9 and an underscore.</p>
<p><i>is_achar</i></p>
<p><i>name_translate</i></p>
<p>Convert an ISO-9660 file name that stored in a directory entry into what is usually listed as the file name in a listing. wercase name, and remove trailing ;1's or .;1's and turn the others into version numbers.</p>
<p><i>name_translate_ext</i></p>
<p>Convert an ISO-9660 file name that stored in a directory entry into what is usually listed as the file name in a listing. Lowercase name if no Joliet Extension interpretation. Remove trailing ;1's or .;1's and turn the others into version numbers.</p>
<p><i>strncpy_pad</i></p>
<p>Pad string src with spaces to size len and copy this to dst. If len is less than the length of src, dst will be truncated to the first len characters of src.</p>
<p>src can also be scanned to see if it contains only ACHARs, DCHARs, 7-bit ASCII chars depending on the enumeration _check.</p>
<p>In addition to getting changed, dst is the return value. Note: this string might not be undef terminated.</p> <h3>File and Directory Names</h3>
<p><i>dirname_valid_p</i></p>
<p>Check that psz_path is a valid ISO-9660 directory name.</p>
<p>A valid directory name should not start out with a slash (/), dot (.) or null byte, should be less than 37 characters long, have no more than 8 characters in a directory component which is separated by a /, and consist of only DCHARs.</p>
<p>1 is returned if psz_path is valid.</p>
<p><i>pathname_isofy</i></p>
<p>Take psz_path and a version number and turn that into a ISO-9660 pathname. (That is just the pathname followed by &quot;;&quot; and the version number. For example, mydir/file.ext -&gt; MYDIR/FILE.EXT;1 for version 1. The resulting ISO-9660 pathname is returned.</p>
<p><i>pathname_valid_p</i></p>
<p>Check that psz_path is a valid ISO-9660 pathname.</p>
<p>A valid pathname contains a valid directory name, if one appears and the filename portion should be no more than 8 characters for the file prefix and 3 characters in the extension (or portion after a dot). There should be exactly one dot somewhere in the filename portion and the filename should be composed of only DCHARs.</p>
<p>1 is returned if psz_path is valid.</p>
<p><i>fs_find_lsn</i></p>
<p>Given a directory pointer, find the filesystem entry that contains lsn and return information about it.</p>
<p>Returns stat_t of entry if we found lsn, or undef otherwise.</p>
<p><i>ifs_find_lsn</i></p>
<p>Given a directory pointer, find the filesystem entry that contains lsn and return information about it.</p>
<p>Returns stat_t of entry if we found lsn, or undef otherwise.</p>
<p><i>fs_stat</i></p>
<p>Return file status for psz_path. undef is returned on error.</p>
<p><i>fs_stat_translate</i></p>
<p>Return file status for path name psz_path. undef is returned on error. pathname version numbers in the ISO 9660 name are dropped, i.e. ;1 is removed and if level 1 ISO-9660 names are lowercased.</p>
<p><i>ifs_stat</i></p>
<p>Return file status for pathname. undef is returned on error.</p>
<p><i>ifs_stat_translate</i></p>
<p>Return file status for path name psz_path. undef is returned on error. pathname version numbers in the ISO 9660 name are dropped, i.e. ;1 is removed and if level 1 ISO-9660 names are lowercased.</p>
<p><i>fs_readdir</i></p>
<p>Read psz_path (a directory) and return a list of iso9660_stat_t pointers for the files inside that directory. The caller must free the returned result.</p>
<p><i>ifs_readdir</i></p>
<p>Read psz_path (a directory) and return a list of iso9660_stat_t pointers for the files inside that directory. The caller must free the returned result.</p>
<p><i>get_dir_len</i></p>
<p>Return the directory name stored in the iso9660_dir_t</p>
<p>A string is allocated: the caller must deallocate.</p>
<p><i>dir_to_name</i></p>
<p><i>get_posix_filemode</i></p>
<p>Returns a POSIX mode for a given p_iso_dirent.</p> <h3>Primary Volume Descriptor Routines</h3>
<p><i>get_application_id</i></p>
<p>Return the PVD's application ID.</p>
<p>undef is returned if there is some problem in getting this.</p>
<p><i>ifs_get_application_id</i></p>
<p>Get the application ID. psz_app_id is set to undef if there is some problem in getting this and 0 is returned.</p>
<p><i>get_preparer_id</i></p>
<p>Return a string containing the preparer id with trailing blanks removed.</p>
<p><i>ifs_get_preparer_id</i></p>
<p>Get the preparer ID. psz_preparer_id is set to undef if there is some problem in getting this and 0 is returned.</p>
<p><i>get_publisher_id</i></p>
<p>Return a string containing the PVD's publisher id with trailing blanks removed.</p>
<p><i>ifs_get_publisher_id</i></p>
<p>Get the publisher ID. psz_publisher_id is set to undef if there is some problem in getting this and 0 is returned.</p>
<p><i>get_pvd_type</i></p>
<p><i>get_pvd_id</i></p>
<p><i>get_pvd_space_size</i></p>
<p><i>get_pvd_block_size</i></p>
<p><i>get_pvd_version</i></p>
<p>Return the primary volume id version number (of pvd). If there is an error 0 is returned.</p>
<p><i>get_system_id</i></p>
<p>Return a string containing the PVD's system id with trailing blanks removed.</p>
<p><i>ifs_get_system_id</i></p>
<p>Get the system ID. psz_system_id is set to undef if there is some problem in getting this and 0 is returned.</p>
<p><i>get_root_lsn</i></p>
<p>Return the LSN of the root directory for pvd. If there is an error CDIO_INVALID_LSN is returned.</p>
<p><i>get_volume_id</i></p>
<p>Return the PVD's volume ID.</p>
<p><i>ifs_get_volume_id</i></p>
<p>Get the system ID. psz_system_id is set to undef if there s some problem in getting this and 0 is returned.</p>
<p><i>get_volumeset_id</i></p>
<p>Return the PVD's volumeset ID. undef is returned if there is some problem in getting this.</p>
<p><i>ifs_get_volumeset_id</i></p>
<p>Get the systemset ID. psz_systemset_id is set to undef if there is some problem in getting this and 0 is returned.</p> <h3>Path Table Routines</h3>
<p><i>iso9660_pathtable_init</i></p>
<p>Zero out pathable. Do this first.</p>
<p><i>pathtable_get_size</i></p>
<p><i>pathtable_l_add_entry</i></p>
<p><i>pathtable_m_add_entry</i></p>
<p><i>set_evd</i></p> <h3>Miscellaneous</h3>
<p><i>get_joliet_level</i></p>
<p>Return the Joliet level recognized for p_iso.</p>
<p><i>ifs_is_xa</i></p>
<p>Return 1 if ISO 9660 image has extended attrributes (XA).</p> <h2>METHODS</h2> <h3>this</h3>
<p>This seems to be an artifact of SWIG.</p> <h2>SEE ALSO</h2>
<p>&lt;http://www.gnu.org/software/libcdio&gt; has documentation on libcdio including the a manual and the API via doxygen.</p> <h2>AUTHORS</h2>
<p>Rocky Bernstein &quot;&lt;rocky at cpan.org&gt;&quot;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006, 2008, 2011, 2017 Rocky Bernstein &lt;rocky@cpan.org&gt;</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
