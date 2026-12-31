---

title: "efi_get_variable_attributes(3)"
name: "efi_get_variable_attributes"
section: "3"
letter: "e"
url: "/docs/linux/man/3-efi_get_variable_attributes/"
description: "efi_variables_supported, efi_del_variable, efi_get_variable, efi_get_variable_attributes, efi_get_variable_size, efi_set_variable – manipulate UEFI variables"
---

<p>efi_variables_supported, efi_del_variable, efi_get_variable, efi_get_variable_attributes, efi_get_variable_size, efi_set_variable – manipulate UEFI variables</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;efivar.h&gt;
int efi_variables_supported(void);
int efi_del_variable(efi_guid_t guid, const char *name);
int efi_get_variable(efi_guid_t guid, const char *name,
				 void **data, ssize_t *data_size,
				 uint32_t *attributes);
int efi_get_variable_attributes(efi_guid_t guid, const char *name,
						  uint32_t *attributes);
int efi_get_variable_exists(efi_guid_t guid, const char *name);
int efi_get_variable_size(efi_guid_t guid, const char *name,
					 size_t *size);
int efi_append_variable(efi_guid_t guid, const char *name,
				 void *data, size_t data_size,
				 uint32_t attributes);
int efi_set_variable(efi_guid_t guid, const char *name,
				 void *data, size_t data_size,
				 uint32_t attributes, mode_t mode);
int efi_get_next_variable_name(efi_guid_t **guid, char **name);
int efi_str_to_guid(const char *s, efi_guid_t *guid);
int efi_guid_to_str(const efi_guid_t *guid, char **sp);
int efi_name_to_guid(const char *name, efi_guid_t *guid);
int efi_id_guid_to_guid(const char *id_guid, efi_guid_t *guid);
int efi_guid_to_name(efi_guid_t *guid, char **name);
int efi_guid_to_id_guid(efi_guid_t *guid, char **id_guid);
int efi_guid_to_symbol(efi_guid_t *guid, char **symbol);
int efi_symbol_to_guid(const char *symbol, efi_guid_t *guid);</code></pre><h2>DESCRIPTION</h2>
<p><b>efi_variables_supported</b>() tests if the UEFI variable facility is supported on the current machine.</p>
<p><b>efi_del_variable</b>() deletes the variable specified by <i>guid</i> and <i>name</i>.</p>
<p><b>efi_get_variable</b>() gets the variable specified by <i>guid</i> and <i>name</i>. The value is stored in <i>data</i>, its size in <i>data_size</i>, and its attributes are stored in <i>attributes</i>.</p>
<p><b>efi_get_variable_attributes</b>() gets attributes for the variable specified by <i>guid</i> and <i>name</i>.</p>
<p><b>efi_get_variable_exists</b>() gets if the variable specified by <i>guid</i> and <i>name</i> exists.</p>
<p><b>efi_get_variable_size</b>() gets the size of the data for the variable specified by <i>guid</i> and <i>name</i>.</p>
<p><b>efi_append_variable</b>() appends <i>data</i> of size <i>size</i> to the variable specified by <i>guid</i> and <i>name</i>.</p>
<p><b>efi_set_variable</b>() sets the variable specified by <i>guid</i> and <i>name</i>, and sets the file mode to <i>mode</i>, subject to umask. Note that the mode will not persist across a reboot, and that the permissions only apply if on systems using efivarfs.</p>
<p><b>efi_get_next_variable_name</b>() iterates across the currently extant variables, passing back a guid and name.</p>
<p><b>efi_str_to_guid</b>() parses a UEFI GUID from string form to an efi_guid_t the caller provides</p>
<p><b>efi_guid_to_str</b>() Creates a string representation of a UEFI GUID. If sp is NULL, it returns how big the string would be. If sp is not NULL but *sp is NULL, it allocates a string and returns it with. It is the caller's responsibility to free this string. If sp is not NULL and *sp is not NULL, <b>efi_guid_to_str</b>() assumes there is an allocation of suitable size and uses it.</p>
<p><b>efi_name_to_guid</b>() translates from a well known name to an efi_guid_t the caller provides.</p>
<p><b>efi_guid_to_name</b>() translates from an efi_guid_t to a well known name. If the supplied GUID does not have a well known name, this function is equivalent to <b>efi_guid_to_str</b>().</p>
<p><b>efi_guid_to_id_guid</b>() translates from an efi_guid_t to an {ID GUID}. If the supplied GUID has a well known name, the {ID GUID} will be of the form &quot;{name_here}&quot;. If not, it will be of the form &quot;{66b2af1c-6211-4082-95cb-9f73a4795a7e}&quot;.</p>
<p><b>efi_id_guid_to_guid</b>() translates from an {ID GUID} to an efi_guid_t the caller provides.</p>
<p><b>efi_guid_to_symbol</b>() translates from an efi_guid_t to a unique (within libefivar) C-style symbol name. These symbol names are useful for printing as a unique, easily parsed identifier, and are also provide by the library and its header files.</p>
<p><b>efi_symbol_to_guid</b>() translates from a libefivar efi_guid_$FOO symbol name to an efi_guid_t the caller provides.</p> <h2>RETURN VALUE</h2>
<p><b>efi_variables_supported</b>() returns true if variables are supported on the running hardware, and false if they are not.</p>
<p><b>efi_get_next_variable_name</b>() returns 0 when iteration has completed, 1 when iteration has not completed, and -1 on error. In the event of an error, <i><a href="/docs/linux/man/3-errno/">errno</a></i>(3) is set appropriately.</p>
<p><b>efi_del_variable</b>(), <b>efi_get_variable</b>(), <b>efi_get_variable_attributes</b>(), <b>efi_get_variable_exists</b>(), <b>efi_get_variable_size</b>(), <b>efi_append_variable</b>(), <b>efi_set_variable</b>(), <b>efi_str_to_guid</b>(), <b>efi_guid_to_str</b>(), <b>efi_name_to_guid</b>(), and <b>efi_guid_to_name</b>() return negative on error and zero on success.</p> <h2>AUTHORS</h2>
<pre>Peter Jones &lt;pjones@redhat.com&gt;</pre>
