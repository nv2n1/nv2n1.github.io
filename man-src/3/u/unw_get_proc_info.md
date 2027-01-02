---
title: "unw_get_proc_info(3)"
name: "unw_get_proc_info"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unw_get_proc_info/"
description: "unw_get_proc_info – get info on current procedure"
---

<p>unw_get_proc_info -- get info on current procedure</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libunwind.h&gt;
int unw_get_proc_info(unw_cursor_t *cp, unw_proc_info_t *pip);</code></pre><h2>DESCRIPTION</h2>
<p>The unw_get_proc_info() routine returns auxiliary information about the procedure that created the stack frame identified by argument cp. The pip argument is a pointer to a structure of type unw_proc_info_t which is used to return the information. The unw_proc_info_t has the following members:</p>
<dl> 
<dt>unw_word_t start_ip</dt> 
<dd>The address of the first instruction of the procedure. If this address cannot be determined (e.g., due to lack of unwind information), the start_ip member is cleared to 0.</dd> 
<dt>unw_word_t end_ip</dt> 
<dd>The address of the first instruction <i>beyond</i> the end of the procedure. If this address cannot be determined (e.g., due to lack of unwind information), the end_ip member is cleared to 0.</dd> 
<dt>unw_word_t lsda</dt> 
<dd>The address of the language-specific data area (LSDA). This area normally contains language-specific information needed during exception handling. If the procedure has no such area, this member is cleared to 0.</dd> 
<dt>unw_word_t handler</dt> 
<dd>The address of the exception handler routine. This is sometimes called the <i>personality</i> routine. If the procedure does not define a personality routine, the handler member is cleared to 0.</dd> 
<dt>unw_word_t gp</dt> 
<dd>The global pointer of the procedure. On platforms that do not use a global pointer, this member may contain an undefined value. On all other platforms, it must be set either to the correct global pointer value of the procedure or to 0 if the proper global pointer cannot be obtained for some reason.</dd> 
<dt>unw_word_t flags</dt> 
<dd>A set of flags. There are currently no target-independent flags. For the IA-64 target, the flag UNW_PI_FLAG_IA64_RBS_SWITCH is set if the procedure may switch the register backing store.</dd> 
<dt>int format</dt> 
<dd>The format of the unwind info for this procedure. If the unwind info consists of dynamic procedure info, format is equal to UNW_INFO_FORMAT_DYNAMIC. If the unwind info consists of a (target-specific) unwind table, it is equal to UNW_INFO_FORMAT_TABLE. All other values are reserved for future use by libunwind. This member exists for use by the find_proc_info() callback (see unw_create_addr_space(3libunwind)). The unw_get_proc_info() routine may return an undefined value in this member.</dd> 
<dt>int unwind_info_size</dt> 
<dd>The size of the unwind info in bytes. This member exists for use by the find_proc_info() callback (see unw_create_addr_space(3libunwind)). The unw_get_proc_info() routine may return an undefined value in this member.</dd> 
<dt>void *unwind_info</dt> 
<dd>The pointer to the unwind info. If no unwind info is available, this member must be set to NULL. This member exists for use by the find_proc_info() callback (see unw_create_addr_space(3libunwind)). The unw_get_proc_info() routine may return an undefined value in this member.</dd>
</dl>
<p>Note that for the purposes of libunwind, the code of a procedure is assumed to occupy a single, contiguous range of addresses. For this reason, it is always possible to describe the extent of a procedure with the start_ip and end_ip members. If a single function/routine is split into multiple, discontiguous pieces, libunwind will treat each piece as a separate procedure.</p> <h2>RETURN VALUE</h2>
<p>On successful completion, unw_get_proc_info() returns 0. Otherwise the negative value of one of the error codes below is returned.</p> <h2>THREAD AND SIGNAL SAFETY</h2>
<p>unw_get_proc_info() is thread safe. If cursor cp is in the local address space, this routine is also safe to use from a signal handler.</p> <h2>ERRORS</h2>
<dl> 
<dt>UNW_EUNSPEC</dt> 
<dd>An unspecified error occurred.</dd> 
<dt>UNW_ENOINFO</dt> 
<dd>Libunwind was unable to locate unwind info for the procedure.</dd> 
<dt>UNW_EBADVERSION</dt> 
<dd>The unwind info for the procedure has version or format that is not understood by libunwind.</dd>
</dl>
<p>In addition, unw_get_proc_info() may return any error returned by the access_mem() callback (see unw_create_addr_space(3libunwind)).</p> <h2>SEE ALSO</h2>
<p>libunwind(3libunwind), unw_create_addr_space(3libunwind), unw_get_proc_name(3libunwind)</p> <h2>AUTHOR</h2>
<p>David Mosberger-Tang <br/> Email: <b>dmosberger@gmail.com</b> <br/> WWW: <b>http://www.nongnu.org/libunwind/</b>.</p>
