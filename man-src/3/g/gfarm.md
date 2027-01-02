---
title: "gfarm(3)"
name: "gfarm"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfarm/"
description: "gfarm – Gfarm file system API library"
---

<p>gfarm – Gfarm file system API library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gfarm/gfarm.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The Gfarm library provides an interface layer to the Gfarm file system. This manual gives an overview of the library. For details, refer to a manual page of each function.</p> <h3>Initialize / Finalize</h3>
<p><b>gfarm_initialize</b>() function is used for the initilization of the Gfarm library, and <b>gfarm_terminate</b>() function is used for the termination of the library.</p> <h3>File input/output operations</h3>
<p>To open an existing file as a stream, <b>gfs_pio_open</b>() function is used. To create an file and open the file as a stream, <b>gfs_pio_create</b>() function is used. <b>gfs_pio_close</b>() function is used to close such streams.</p>
<p><b>gfs_pio_error</b>() function is used to see whether an error happens or not about a stream. <b>gfs_pio_eof</b>() function is used to see whether a stream, which is opened for read, already reaches end-of-file or not. <b>gfs_pio_seek</b>() function changes the current position of the stream.</p>
<p><b>gfs_pio_getc</b>() function reads a character from a stream, and <b>gfs_pio_ungetc</b>() function puts back a character to a stream. <b>gfs_pio_getline</b>() function, <b>gfs_pio_gets</b>() function, and <b>gfs_pio_readline</b>() function read one line from a stream, and <b>gfs_pio_readdelim</b>() function reads from stream until delimiter character, specified by the function argument, appears. <b>gfs_pio_read</b>() function reads specified bytes from a stream.</p>
<p><b>gfs_pio_putc</b>() function writes one character to a stream, and <b>gfs_pio_putline</b>() function and <b>gfs_pio_puts</b>() function write one line to a stream. <b>gfs_pio_write</b>() function writes specified bytes to a stream. <b>gfs_pio_flush</b>() function, <b>gfs_pio_sync</b>() function and <b>gfs_pio_datasync</b>() function moves buffered data to a storage device. <b>gfs_pio_truncate</b>() function truncates a file.</p> <h3>Directory access</h3>
<p><b>gfs_opendir</b>() function opens a directory, and <b>gfs_readdir</b>() function retrieves entries of the directory. <b>gfs_closedir</b>() function closes the directory.</p>
<p>A gfs_glob_t data, which is initialized by <b>gfs_glob_init</b>() function, can be passed to <b>gfs_glob</b>() function, and the gfs_glob function returns list of matched file/directory names in the gfs_glob_t. The gfs_glob_t must be released by <b>gfs_glob_free</b>() function. <b>gfs_glob_add</b>() function is used add an entry to gfs_glob_t.</p> <h3>File / Directory manipulation</h3>
<p><b>gfs_chmod</b>() function changes the mode of a file, and <b>gfs_chown</b>() function changes the owner of a file, and <b>gfs_utimes</b>() function changes file's modification time and access time.</p>
<p><b>gfs_mkdir</b>() function creates a directory, and <b>gfs_rmdir</b>() function removes a directory. <b>gfs_unlink</b>() function removes a file, and <b>gfs_rename</b>() function renames a file or a directory.</p>
<p><b>gfs_stat</b>() function returns information like size, modified/access time, etc. The struct gfs_stat returned by gfs_stat function must be released by <b>gfs_stat_free</b>() function.</p> <h3>ACL (Access Control List) OPERATIONS</h3>
<p><b>gfs_acl_init</b>() function is used for the initilization of an ACL structure (gfarm_acl_t), and <b>gfs_acl_free</b>() function is used to release the ACL structure. <b>gfs_acl_dup</b>() function duplicates an ACL structure.</p>
<p><b>gfs_acl_create_entry</b>() function creates an ACL entry (gfarm_acl_entry_t) in an ACL structure, and <b>gfs_acl_get_entry</b>() function gets an ACL entry from the ACL structure, and <b>gfs_acl_delete_entry</b>() function removes an ACL entry from the ACL structure.</p>
<p><b>gfs_acl_valid</b>() function checks an ACL structure for validity. gfs_acl_check function can check more for validity.</p>
<p><b>gfs_acl_calc_mask</b>() function calculates and sets an ACL permissions of a GFARM_ACL_MASK type entry in an ACL structure.</p>
<p><b>gfs_acl_get_tag_type</b>() function gets an ACL tag (gfarm_acl_tag_t) (type of ACL entry) from an ACL entry. <b>gfs_acl_set_tag_type</b>() function sets an ACL tag of an ACL entry.</p>
<p><b>gfs_acl_get_permset</b>() function gets an ACL permission-set (gfarm_acl_permset_t) from an ACL entry. <b>gfs_acl_set_permset</b>() function an ACL permission-set of an ACL entry.</p>
<p><b>gfs_acl_add_perm</b>() function adds an ACL permission (gfarm_acl_perm_t) to an ACL permission-set. <b>gfs_acl_clear_perms</b>() clears all ACL permissions from an ACL permission-set. <b>gfs_acl_delete_perm</b>() function deletes a permission from an ACL permission-set.</p>
<p><b>gfs_acl_get_qualifier</b>() function gets a username/groupname from an ACL entry. GFARM_ACL_USER/GFARM_ACL_GROUP tag entries have a username/groupname. <b>gfs_acl_set_qualifier</b>() function sets a username/groupname of an ACL entry.</p>
<p><b>gfs_acl_delete_def_file</b>() function deletes a Default ACL from a file or directory. <b>gfs_acl_get_file</b>() function gets an ACL structure of a file or directory. <b>gfs_acl_set_file</b>() function replaces an ACL structure of a file or directory. Before using this function, the ACL structure must be sorted by gfs_acl_sort function.</p>
<p><b>gfs_acl_to_text</b>() function converts an ACL structure to an ACL text. gfs_acl_to_any_text function is more functional than this function. <b>gfs_acl_from_text</b>() function creates an ACL structure from an ACL text.</p>
<p><b>gfs_acl_get_perm</b>() function tests for an ACL permission in an ACL permission set.</p>
<p><b>gfs_acl_check</b>() function checks an ACL structure for validity. And, this function can get the place of the error and the ACL error code. This function is more functional than gfs_acl_valid function. <b>gfs_acl_error</b>() function converts an ACL error code of gfs_acl_check function to a text message.</p>
<p><b>gfs_acl_entries</b>() function returns the number of entries in an ACL structure.</p>
<p><b>gfs_acl_equiv_mode</b>() checks for an equivalent ACL structure. An equivalent ACL structure has only base ACL entries of tag types (GFARM_ACL_USER_OBJ, GFARM_ACL_GROUP_OBJ, GFARM_ACL_OTHER). And, this function can create a file permission bits (gfarm_mode_t) from base ACL entries.</p>
<p><b>gfs_acl_cmp</b>() function compares two ACL structures.</p>
<p><b>gfs_acl_from_mode</b>() function creates an ACL structure from file permission bits (gfarm_mode_t).</p>
<p><b>gfs_acl_to_any_text</b>() function converts an ACL structure to an ACL text. This function has some options for output format. This function is more functional than gfs_acl_to_text function.</p>
<p><b>gfs_acl_to_xattr_value</b>() converts an ACL structure to ACL binary data for Extended Attribute value. Before using this function, the ACL structure must be sorted by gfs_acl_sort function. <b>gfs_acl_from_xattr_value</b>() converts ACL binary data for Extended Attribute value to an ACL structure.</p>
<p><b>gfs_acl_sort</b>() function sorts ACL entries of an ACL structure in ACL validity order.</p>
<p><b> gfs_acl_from_text_with_default</b>() function creates two ACL structures (Access ACL and Default ACL) from an ACL text which includes &quot;default:&quot; prefix.</p> <h3>Error handling</h3>
<p>Most Gfarm API returns the Gfarm error code in gfarm_error_t. <b>gfarm_error_string</b>() function returns a string describing the Gfarm error code. <b>gfarm_errno_to_error</b>() function translates the error number (errno) to the Gfarm error code. <b>gfarm_error_to_errno</b>() function translates the Gfarm error code to the error number.</p> <h3>String Array manipulation utilities</h3>
<p>A gfarm_stringlist type variable represents an array of strings, and this type is initialized by <b>gfarm_stringlist_init</b>() function. <b>gfarm_stringlist_add</b>() function is used to add a string to a gfarm_stringlist. <b>gfarm_stringlist_cat</b>() function is used to add strings to a gfarm_stringlist. <b>gfarm_stringlist_free</b>() function releases gfarm_stringlist. <b>gfarm_stringlist_elem</b>() function or GFARM_STRINGLIST_ELEM() macro can be used to access each string of an array. <b>gfarm_stringlist_length</b>() function can be used to see number of strings in an array.</p>
<p><b>gfarm_strings_free_deeply</b>() function releases a string array and each element of the array by calling standard library function free().</p> <h3>String Array manipulation macros</h3>
<p>GFARM_STRINGLIST_ELEM(list, i)</p>
<p>represents <i>i</i>-th element of the <i>list</i> argument which type is gfarm_stringlist. This macro can be used as a L-value. If this macro is used as a value, it returns same result with <b>gfarm_stringlist_elem</b>() function.</p>
<p>GFARM_STRINGLIST_STRARRAY(list)</p>
<p>returns pointer to first element of the <i>list</i> argument which type is gfarm_stringlist. The type of the return value is a pointer to pointer to a character.</p>
