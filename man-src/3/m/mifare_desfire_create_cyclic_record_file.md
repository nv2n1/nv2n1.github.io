---
title: "mifare_desfire_create_cyclic_record_file(3)"
name: "mifare_desfire_create_cyclic_record_file"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mifare_desfire_create_cyclic_record_file/"
description: "mifare_desfire_create_cyclic_record_file – Mifare DESFire Manipulation Functions"
---

<p><code>mifare_desfire_connect</code>, <code>mifare_desfire_disconnect</code>. <code>mifare_desfire_authenticate</code>, <code>mifare_desfire_authenticate_aes</code>, <code>mifare_desfire_authenticate_iso</code>, <code>mifare_desfire_change_key_settings</code>, <code>mifare_desfire_get_key_settings</code>, <code>mifare_desfire_change_key</code>, <code>mifare_desfire_get_key_version</code>, <code>mifare_desfire_create_application</code>, <code>mifare_desfire_create_application_3k3des</code>, <code>mifare_desfire_create_application_aes</code>, <code>mifare_desfire_create_application_iso</code>, <code>mifare_desfire_create_application_3k3des_iso</code>, <code>mifare_desfire_create_application_aes_iso</code>, <code>mifare_desfire_delete_application</code>, <code>mifare_desfire_get_application_ids</code>, <code>mifare_desfire_free_application_ids</code>, <code>mifare_desfire_get_df_names</code>, <code>mifare_desfire_select_application</code>, <code>mifare_desfire_format_picc</code>, <code>mifare_desfire_get_version</code>, <code>mifare_desfire_free_mem</code>, <code>mifare_desfire_set_configuration</code>, <code>mifare_desfire_set_default_key</code>, <code>mifare_desfire_set_ats</code>, <code>mifare_desfire_get_card_uid</code>, <code>mifare_desfire_get_file_ids</code>, <code>mifare_desfire_get_iso_file_ids</code>, <code>mifare_desfire_get_file_settings</code>, <code>mifare_desfire_change_file_settings</code>, <code>mifare_desfire_create_std_data_file</code>, <code>mifare_desfire_create_std_data_file_iso</code>, <code>mifare_desfire_create_backup_data_file</code>, <code>mifare_desfire_create_backup_data_file_iso</code>, <code>mifare_desfire_create_value_file</code>, <code>mifare_desfire_create_linear_record_file</code>, <code>mifare_desfire_create_linear_record_file_iso</code>, <code>mifare_desfire_create_cyclic_record_file</code>, <code>mifare_desfire_create_cyclic_record_file_iso</code>, <code>mifare_desfire_delete_file</code>, <code>mifare_desfire_read_data</code>, <code>mifare_desfire_read_data_ex</code>, <code>mifare_desfire_write_data</code>, <code>mifare_desfire_write_data_ex</code>, <code>mifare_desfire_get_value</code>, <code>mifare_desfire_get_value_ex</code>, <code>mifare_desfire_credit</code>, <code>mifare_desfire_credit_ex</code>, <code>mifare_desfire_debit</code>, <code>mifare_desfire_debit_ex</code>, <code>mifare_desfire_limited_credit</code>, <code>mifare_desfire_limited_credit_ex</code>, <code>mifare_desfire_write_record</code>, <code>mifare_desfire_write_record_ex</code>, <code>mifare_desfire_read_records</code>, <code>mifare_desfire_read_records_ex</code>, <code>mifare_desfire_clear_record_file</code>, <code>mifare_desfire_commit_transaction</code>, <code>mifare_desfire_abort_transaction</code>, – Mifare DESFire Manipulation Functions</p> <h2>LIBRARY</h2>
<p>Mifare card manipulation library (libfreefare, -lfreefare)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;freefare.h&gt;
int
mifare_desfire_connect(MifareTag tag);
int
mifare_desfire_disconnect(MifareTag tag);
int
mifare_desfire_authenticate(MifareTag tag, uint8_t key_no, MifareDESFireKey key);
int
mifare_desfire_authenticate_aes(MifareTag tag, uint8_t key_no, MifareDESFireKey key);
int
mifare_desfire_authenticate_iso(MifareTag tag, uint8_t key_no, MifareDESFireKey key);
int
mifare_desfire_change_key_settings(MifareTag tag, uint8_t settings);
int
mifare_desfire_get_key_settings(MifareTag tag, uint8_t *settings, uint8_t *max_keys);
int
mifare_desfire_change_key(MifareTag tag, uint8_t key_no, MifareDESFireKey new_key, MifareDESFireKey old_key);
int
mifare_desfire_get_key_version(MifareTag tag, uint8_t key_no, uint8_t *version);
int
mifare_desfire_create_application(MifareTag tag, MifareDESFireAID aid, uint8_t settings, uint8_t key_no);
int
mifare_desfire_create_application_aes(MifareTag tag, MifareDESFireAID aid, uint8_t settings, uint8_t key_no);
int
mifare_desfire_create_application_3k3des(MifareTag tag, MifareDESFireAID aid, uint8_t settings, uint8_t key_no);
int
mifare_desfire_create_application_iso(MifareTag tag, MifareDESFireAID aid, uint8_t settings, uint8_t key_no, int want_iso_file_identifiers, uint16_t iso_file_id, uint8_t *iso_file_name, size_t iso_file_name_len);
int
mifare_desfire_create_application_3k3des_iso(MifareTag tag, MifareDESFireAID aid, uint8_t settings, uint8_t key_no, int want_iso_file_identifiers, uint16_t iso_file_id, uint8_t *iso_file_name, size_t iso_file_name_len);
int
mifare_desfire_create_application_aes_iso(MifareTag tag, MifareDESFireAID aid, uint8_t settings, uint8_t key_no, int want_iso_file_identifiers, uint16_t iso_file_id, uint8_t *iso_file_name, size_t iso_file_name_len);
int
mifare_desfire_delete_application(MifareTag tag, MifareDESFireAID aid);
int
mifare_desfire_get_application_ids(MifareTag tag, MifareDESFireAID *aids[], size_t *count);
void
mifare_desfire_free_application_ids(MifareDESFireAID aids[]);
int
mifare_desfire_get_df_names(MifareTag tag, MifareDESFireDF *dfs[], size_t *count);
int
mifare_desfire_select_application(MifareTag tag, MifareDESFireAID aid);
int
mifare_desfire_format_picc(MifareTag tag);
int
mifare_desfire_get_version(MifareTag tag, struct mifare_desfire_version_info *version_info);
int
mifare_desfire_free_mem(MifareTag tag, uint32_t *size);
int
mifare_desfire_set_configuration(MifareTag tag, bool disable_format, bool enable_random_uid);
int
mifare_desfire_set_default_key(MifareTag tag, MifareDESFireKey key);
int
mifare_desfire_set_ats(MifareTag tag, uint8_t *ats);
int
mifare_desfire_get_card_uid(MifareTag tag, char **uid);
int
mifare_desfire_get_file_ids(MifareTag tag, uint8_t *files[], size_t *count);
int
mifare_desfire_get_iso_file_ids(MifareTag tag, uint16_t *files[], size_t *count);
int
mifare_desfire_get_file_settings(MifareTag tag, uint8_t file_no, struct mifare_desfire_file_settings *settings);
int
mifare_desfire_change_file_settings(MifareTag tag, uint8_t file_no, uint8_t communication_settings, uint16_t access_rights);
int
mifare_desfire_create_std_data_file(MifareTag tag, uint8_t file_no, uint8_t communication_settings, uint16_t access_rights, uint32_t file_size);
int
mifare_desfire_create_std_data_file_iso(MifareTag tag, uint8_t file_no, uint8_t communication_settings, uint16_t access_rights, uint32_t file_size, uint16_t iso_file_id);
int
mifare_desfire_create_backup_data_file(MifareTag tag, uint8_t file_no, uint8_t communication_settings, uint16_t access_rights, uint32_t file_size);
int
mifare_desfire_create_backup_data_file_iso(MifareTag tag, uint8_t file_no, uint8_t communication_settings, uint16_t access_rights, uint32_t file_size, uint16_t iso_file_id);
int
mifare_desfire_create_value_file(MifareTag tag, uint8_t file_no, uint8_t communication_settings, uint16_t access_rights, int32_t lower_limit, int32_t upper_limit, int32_t value, uint8_t limited_credit_enable);
int
mifare_desfire_create_linear_record_file(MifareTag tag, uint8_t file_no, uint8_t communication_settings, uint16_t access_rights, uint32_t record_size, uint32_t max_number_of_records);
int
mifare_desfire_create_linear_record_file_iso(MifareTag tag, uint8_t file_no, uint8_t communication_settings, uint16_t access_rights, uint32_t record_size, uint32_t max_number_of_records);
int
mifare_desfire_create_cyclic_record_file(MifareTag tag, uint8_t file_no, uint8_t communication_settings, uint16_t access_rights, uint32_t record_size, uint32_t max_number_of_records, uint16_t iso_file_id);
int
mifare_desfire_create_cyclic_record_file_iso(MifareTag tag, uint8_t file_no, uint8_t communication_settings, uint16_t access_rights, uint32_t record_size, uint32_t max_number_of_records, uint16_t iso_file_id);
int
mifare_desfire_delete_file(MifareTag tag, uint8_t file_no);
ssize_t
mifare_desfire_read_data(MifareTag tag, uint8_t file_no, off_t offset, size_t length, void *data);
ssize_t
mifare_desfire_read_data_ex(MifareTag tag, uint8_t file_no, off_t offset, size_t length, void *data, int cs);
ssize_t
mifare_desfire_write_data(MifareTag tag, uint8_t file_no, off_t offset, size_t length, void *data);
ssize_t
mifare_desfire_write_data_ex(MifareTag tag, uint8_t file_no, off_t offset, size_t length, void *data, int cs);
int
mifare_desfire_get_value(MifareTag tag, uint8_t file_no, int32_t *value);
int
mifare_desfire_get_value_ex(MifareTag tag, uint8_t file_no, int32_t *value, int cs);
int
mifare_desfire_credit(MifareTag tag, uint8_t file_no, int32_t amount);
int
mifare_desfire_credit_ex(MifareTag tag, uint8_t file_no, int32_t amount, int cs);
int
mifare_desfire_debit(MifareTag tag, uint8_t file_no, int32_t amount);
int
mifare_desfire_debit_ex(MifareTag tag, uint8_t file_no, int32_t amount, int cs);
int
mifare_desfire_limited_credit(MifareTag tag, uint8_t file_no, int32_t amount);
int
mifare_desfire_limited_credit_ex(MifareTag tag, uint8_t file_no, int32_t amount, int cs);
ssize_t
mifare_desfire_write_record(MifareTag tag, uint8_t file_no, off_t offset, size_t length, void *data);
ssize_t
mifare_desfire_write_record_ex(MifareTag tag, uint8_t file_no, off_t offset, size_t length, void *data, int cs);
ssize_t
mifare_desfire_read_records(MifareTag tag, uint8_t file_no, off_t offset, size_t length, void *data);
ssize_t
mifare_desfire_read_records_ex(MifareTag tag, uint7_t file_no, off_t offset, size_t length, void *data, int cs);
int
mifare_desfire_clear_record_file(MifareTag tag, uint8_t file_no);
int
mifare_desfire_commit_transaction(MifareTag tag);
int
mifare_desfire_abort_transaction(MifareTag tag);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>mifare_desfire_*</code>() functions allows management of Mifare DESFire tags.</p> <h3>Card-level operations</h3>
<p>The <code>mifare_desfire_connect</code>() and <code>mifare_desfire_disconnect</code>() functions activates and deactivates the provided <var>tag</var>. All <code>mifare_desfire_*</code>() functions that operates on a <var>tag</var> require it to be on activated.</p>
<p>After activation, the selected application is the master application. It is possible to select another application using the <code>mifare_desfire_select_application</code>() function (see bellow).</p>
<p>The <code>mifare_desfire_get_version</code>() function retrieve various information about the provided <var>tag</var>, including UID, batch number, production date, and hardware and software information. Refer to the freefare.h header file for details about the <var>version_info</var> field.</p>
<p>The <code>mifare_desfire_free_mem</code>() functions returns the <var>size</var> of the free memory on the PICC (in bytes).</p>
<p>The <code>mifare_desfire_set_configuration</code>() function can be used to deactivate the format function when setting <var>disable_format</var> to a value different from 0, or swicth the card to use random UDI setting <var>enable_random_uid</var> to a non-zero value.</p>
<p>The <var>mifare_desfire_set_default_key</var> function sets the <var>key</var> argument as the default key for new applications.</p>
<p>The <code>mifare_desfire_set_ats</code> function replace the ATS bytes returned by PICC when it is selected.</p>
<p>The <code>mifare_desfire_get_card_uid</code> function can be used with a PICC configured for using random UID to retrieve the original UID of the target.</p>
<p>The <code>mifare_desfire_format_picc</code>() function resets <var>tag</var> to factory defaults. For this function to work, a previous authentication with the card master key is required.</p> <h3>Application-level operations</h3>
<p>The <code>mifare_desfire_select_application</code>() function makes the application identified by <var>aid</var> the active one. Further file operations will be performed in the context of this application. After a call to <var>mifare_desfire_connect</var>, the default application is the card master application. It can be selected again calling the <code>mifare_desfire_select_application</code>() function either with an <var>aid</var> with all its fields set to 0, or by providing the NULL <var>aid</var>.</p>
<p>The <code>mifare_desfire_authenticate</code>() function performs an authentication using the key number <var>key_no</var> on the card and the <var>key</var> (3)DES key on <var>tag</var>.</p>
<p>The <code>mifare_desfire_authenticate_aes</code>() function performs an authentication using an AES <var>key</var>.</p>
<p>The <code>mifare_desfire_authenticate_iso</code>() function performs an ISO authentication using either a 3DES or a 3K3DES <var>key</var>.</p>
<p>The <code>mifare_desfire_get_key_settings</code>() function, returns the <var>settings</var> and the number of keys <var>max_keys</var> of the selected application.</p>
<p>The <code>mifare_desfire_change_key_settings</code>() function changes the selected application settings to <var>settings</var>. The application number of keys cannot be changed after the application has been created.</p>
<p>The <code>mifare_desfire_change_key</code>() changes the key <var>key_no</var> from <var>old_key</var> to <var>new_key</var> on <var>tag</var>. Depending on the application settings, a previous authentication with the same key or another key may be required.</p>
<p>The <code>mifare_desfire_get_key_version</code>() function retrieves the <var>version</var> of the key with number <var>key_no</var> of the selected application.</p>
<p>The <code>mifare_desfire_create_application</code>() function, creates an application with AID <var>aid</var>, the <var>settings</var> key settings and <var>key_no</var> authentication keys. Authentication keys are set to 0 after creation.</p>
<p>The <code>mifare_desfire_create_application_3k3des</code>() and <code>mifare_desfire_create_application_aes</code>() functions acts as the <code>mifare_desfire_create_application</code>() function except that the whole application is configured to use 3K3DES or AES keys. It is possible to achive the same result using the <code>mifare_desfire_create_application</code>() function and ORing the <var>key_no</var> argument with <var>APPLICATION_CRYPTO_3K3DES</var> or <var>APPLICATION_CRYPTO_AES</var> respectively.</p>
<p>The <code>mifare_desfire_create_application_iso</code>() acts as the <code>mifare_desfire_create_application</code>() function but allows one to specify if the created files within the application shall have an ISO file identifier setting <var>want_iso_file_identifiers</var> to a non-NULL value, a DF can be provided using <var>iso_file_id</var>, as long as an optional file name <var>iso_file_name</var> of length <var>iso_file_name_len</var> (in bytes).</p>
<p>The <code>mifare_desfire_create_application_3k3des_iso</code>() and <code>mifare_desfire_create_application_aes_iso</code>() function acts as the regular <code>mifare_desfire_create_application_3k3des</code>() and <code>mifare_desfire_create_application_aes</code>() functions, providing the same extensions ISO parameters of <code>mifare_desfire_create_application_iso</code>().</p>
<p>The <code>mifare_desfire_delete_application</code>() deletes the application identified by AID <var>aid</var>.</p>
<p>The <code>mifare_desfire_get_application_ids</code>() function returns a list of all applications of the card. The <var>aids</var> array has to be freed after usage calling <code>mifare_desfire_free_application_ids</code>().</p>
<p>The <code>mifare_desfire_get_df_names</code>() retrieves the list of DF <var>dfs</var> from <var>tag</var> and set <var>count</var> to the number of idems in the allocated array. Memory has to be freed by the user using <a href="/docs/linux/man/3-free/">free</a>(3).</p> <h3>File-level operations</h3>
<p>The <code>mifare_desfire_get_file_ids</code>() function returns the list of <var>count</var> files in the selected application as <var>files</var>. The memory allocated for <var>files</var> has to be reclaimed using <a href="/docs/linux/man/3-free/">free</a>(3).</p>
<p>The <code>mifare_desfire_get_iso_file_ids</code>() function returns the list of <var>count</var> file ISO identifiers as <var>files</var>. The memory allocated for <var>files</var> has to be reclaimed using <a href="/docs/linux/man/3-free/">free</a>(3).</p>
<p>The <code>mifare_desfire_get_file_settings</code>() function retrieves the <var>settings</var> of the file <var>file_no</var> of the selected application of <var>tag</var>.</p>
<p>The <code>mifare_desfire_change_file_settings</code>() function change the <var>communication_settings</var> and <var>access_rights</var> of the file <var>file_no</var> of the selected application of <var>tag</var>.</p>
<p>The <code>mifare_desfire_create_*</code>() family of functions create a new file <var>file_no</var> with the provided <var>communication_settings</var> and <var>access_rights</var> on <var>tag.</var></p>
<dl> 
<dt><code>mifare_desfire_create_std_data_file</code>()</dt> 
<dd>creates a standard data file of size <var>file_size</var>.</dd> 
<dt><code>mifare_desfire_create_backup_data_file</code>()</dt> 
<dd>creates a backup data file of size <var>file_size</var>.</dd> 
<dt><code>mifare_desfire_create_value_file</code>()</dt> 
<dd>creates a value file of value <var>value</var> constrained in the range <var>lower_limit</var> <var>upper_limit</var>, and with the <var>limited_credit_enable</var> settings.</dd> 
<dt><code>mifare_desfire_create_linear_record_file</code>()</dt> 
<dd>creates a linear record file that can hold <var>max_number_of_records</var> records of size <var>record_size</var>.</dd> 
<dt><code>mifare_desfire_create_cyclic_record_file</code>()</dt> 
<dd>creates a cyclic record file that can hold <var>max_number_of_records</var> records of size <var>record_size</var>.</dd>
</dl>
<p>The <code>mifare_desfire_create_*_iso</code>() family of functions acts as the functions without the <var>_iso</var> suffix but provide an additionnal argument <var>iso_file_id</var>.</p>
<p>The <code>mifare_desfire_delete_file</code>() removes the file <var>file_no</var> from the selected application of <var>tag</var>.</p> <h3>Data-level operations</h3>
<p>The <code>mifare_desfire_read_data</code>() function reads <var>length</var> bytes of data from offset <var>offset</var> of the file <var>file_no</var> and copies it to <var>data</var>. If <var>length</var> is set to 0, the file is read to end. The function returns the number of bytes read.</p>
<p>The <code>mifare_desfire_write_data</code>() function writes <var>length</var> bytes of data from offset <var>offset</var> of the file <var>file_no</var> and copies it to <var>data</var>. The function returns the number of bytes written.</p>
<p>The <code>mifare_desfire_get_value</code>() reads the <var>value</var> of the file <var>file_no</var> of the selected application.</p>
<p>The <code>mifare_desfire_credit</code>() function adds <var>amount</var> to the value of the file <var>file_no</var> of the selected application.</p>
<p>The <code>mifare_desfire_debit</code>() function substracts <var>amount</var> to the value of the file <var>file_no</var> of the selected application.</p>
<p>to the value of the file <var>file_no</var> of the selected application.</p>
<p>The <code>mifare_desfire_limited_credit</code>() function adds <var>amount</var> to the value of the file <var>file_no</var> of the selected application.</p>
<p>The <code>mifare_desfire_write_record</code>() function writes <var>length</var> records starting at record <var>offset</var> of <var>data</var> in the file <var>file_no</var> and returns the number of bytes written.</p>
<p>The <code>mifare_desfire_read_records</code>() function reads <var>length</var> records starting at record <var>offset</var> from the file <var>file_no</var> and copy them to <var>data</var>, returning the number of bytes read.</p>
<p>The <code>mifare_desfire_clear_record_file</code>() function erase all records from the file <var>file_no</var> of the selected application.</p>
<p>The <code>mifare_desfire_commit_transaction</code>() validates the set of pending changes on the <var>tag</var>, while the <code>mifare_desfire_abort_transaction</code>() rollbacks the changes.</p>
<p>All data-manipulation functions that read data from and write data to files come with an <code>*_ex</code>() variant (e.g. <code>mifare_desfire_read_data_ex</code>()) which accepts an extra parameter <var>cs</var> that defines the communication settings to use. If not provided, the library will try to read-out this value from the file's configuration. Because reading this information may be denied, the <code>*_ex</code>() variant of functions still allows using the library for advanced usage.</p> <h2>RETURN VALUES</h2>
<p>Unless stated otherwise, all other functions return a value greater than or equal to <var>0</var> on success or <var>-1</var> on failure.</p> <h2>SEE ALSO</h2>
<p>freefare(3)</p> <h2>AUTHORS</h2>
<p>Romain Tartiere ⟨romain@il4p.org⟩</p>
