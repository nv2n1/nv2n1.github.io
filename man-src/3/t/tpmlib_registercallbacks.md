---
title: "TPMLIB_RegisterCallbacks(3)"
name: "tpmlib_registercallbacks"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tpmlib_registercallbacks/"
description: "TPMLIB_RegisterCallbacks – Register callbacks for implementing customized behavior of certain functions"
---

<p>TPMLIB_RegisterCallbacks – Register callbacks for implementing customized behavior of certain functions</p> <h2>LIBRARY</h2>
<p>TPM library (libtpms, -ltpms)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtpms/tpm_types.h&gt;
#include &lt;libtpms/tpm_library.h&gt;
#include &lt;libtpms/tpm_error.h&gt;
TPM_RESULT TPMLIB_RegisterCallbacks(struct tpmlibrary_callbacks *);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>TPMLIB_RegisterCallbacks()</b> functions allows to register several callback functions with libtpms that enable a user to implement customized behavior of several library-internal functions. This feature will typically be used if the behavior of the provided internal functions is not as needed. An example would be that libtpms writes all data into files with certain names. If, however, the data needs to be written into a special type of storage the user will register callbacks with the library that are invoked when the TPM needs to write, read or delete data from storage and the user may then implement custom behavior in these functions.</p>
<p>The following shows the data structure used for registering the callbacks.</p>

<pre>    struct libtpms_callbacks {  
            int sizeOfStruct;
            TPM_RESULT (*tpm_nvram_init)(void);
            TPM_RESULT (*tpm_nvram_loaddata)(unsigned char **data,
                                             uint32_t *length,
                                             uint32_t tpm_number,
                                             const char *name);
            TPM_RESULT (*tpm_nvram_storedata)(const unsigned char *data,
                                              uint32_t length,
                                              uint32_t tpm_number,
                                              const char *name);
            TPM_RESULT (*tpm_nvram_deletename)(uint32_t tpm_number,
                                               const char *name,
                                               TPM_BOOL mustExist);
            TPM_RESULT (*tpm_io_init)(void);
            TPM_RESULT (*tpm_io_getlocality)(TPM_MODIFIER_INDICATOR *localityModifer,
                                             uint32_t tpm_number);
            TPM_RESULT (*tpm_io_getphysicalpresence)(TPM_BOOL *physicalPresence,
                                                     uint32_t tpm_number);
    };
</pre>
<p>Currently 7 callbacks are supported. If a callback pointer in the above structure is set to NULL the default library-internal implementation of that function will be used.</p>
<p>If one of the callbacks in either the <i>tpm_nvram</i> or <i>tpm_io</i> group is set, then all of the callbacks in the respective group should be implemented.</p>
<dl> 
<dt><b>tpm_nvram_init</b></dt> 
<dd>This function is called before any access to persistent storage is done. It allows the user to perform initialization of access to persistent storage. <p>Upon success this function should return <b>TPM_SUCCESS</b>, a failure code otherwise.</p> <p>The default implementation requires that the environment variable <i>TPM_PATH</i> is set and points to a directory where the TPM's state can be written to. If the variable is not set, it will return <b>TPM_FAIL</b> and the initialization of the TPM in <b>TPMLIB_MainInit()</b> will fail.</p> </dd> 
<dt><b>tpm_nvram_loaddata</b></dt> 
<dd>This function is called when the TPM wants to load state from persistent storage. The implementing function must allocate a buffer (<i>data</i>) and return it to the TPM along with the length of the buffer (<i>length</i>). The <i>tpm_number</i> is always 0 and can be ignored. The <i>name</i> parameter is either one of <b>TPM_SAVESTATE_NAME</b>, <b>TPM_VOLATILESTATE_NAME</b>, or <b>TPM_PERMANENT_ALL_NAME</b> and indicates which one of the 3 types of state is supposed to be loaded. <p>Upon success this function should return <b>TPM_SUCCESS</b>, a failure code otherwise.</p> <p>The default implementation writes the TPM's state into files in a directory where the <i>TPM_PATH</i> environment variable pointed to when <b>TPMLIB_MainInit()</b> was executed. Failure to write the TPM's state into files will put the TPM into failure mode.</p> <p>If this function is not set (NULL), then the original NVChip file will be read when using a TPM 2. This file contains the memory dump of internal data structures and is neither portable between endianesses or architectures of different sizes (32 bit, 64 bit), nor will it allow handling extensions of those internal data structures it carries through additions in the TPM 2 code. In the worst case this may result in memory access errors by internal functions and result in crashes. Therefore, it is recommended to set this function and handle the writing of the TPM state.</p> </dd> 
<dt><b>tpm_nvram_storedata</b></dt> 
<dd>This function is called when the TPM wants to store state to persistent storage. The <i>data</i> and <i>length</i> parameters provide the data to be stored and the number of bytes. The implementing function must not free the <i>data</i> buffer. The <i>tpm_number</i> is always 0 and can be ignored. The <i>name</i> parameter is either one of <b>TPM_SAVESTATE_NAME</b>, <b>TPM_VOLATILESTATE_NAME</b>, or <b>TPM_PERMANENT_ALL_NAME</b> and indicates which one of the 3 types of state is supposed to be stored. <p>Upon success this function should return <b>TPM_SUCCESS</b>, a failure code otherwise.</p> <p>The default implementation reads the TPM's state from files in a directory where the <i>TPM_PATH</i> environment variable pointed to when <b>TPMLIB_MainInit()</b> was executed. Failure to read the TPM's state from files may put the TPM into failure mode.</p> <p>If this function is not set (NULL), the memory dump will be written to the NVChip file (TPM 2) and the same comments apply as when the <i>tpm_nvram_loaddata</i> interface function is not set.</p> </dd> 
<dt><b>tpm_nvram_deletename</b></dt> 
<dd>This function is called when the TPM wants to delete state on persistent storage. The <i>tpm_number</i> is always 0 and can be ignored. The <i>name</i> parameter is either one of <b>TPM_SAVESTATE_NAME</b>, <b>TPM_VOLATILESTATE_NAME</b>, or <b>TPM_PERMANENT_ALL_NAME</b> and indicates which one of the 3 types of state is supposed to be deleted. The <i>mustExist</i> parameter indicates whether the given data must exist and the implementing function should return <b>TPM_FAIL</b> if the data did not exist. <p>Upon success this function should return <b>TPM_SUCCESS</b>, a failure code otherwise.</p> <p>The default implementation deletes the TPM's state files in a directory where the <i>TPM_PATH</i> environment variable pointed to when <b>TPMLIB_MainInit()</b> was executed. Failure to delete the TPM's state files may put the TPM into failure mode.</p> </dd> 
<dt><b>tpm_io_init</b></dt> 
<dd>This function is called to initialize the IO subsystem of the TPM. <p>Upon success this function should return <b>TPM_SUCCESS</b>, a failure code otherwise.</p> <p>The default implementation simply returns <b>TPM_SUCCESS</b>.</p> </dd> 
<dt><b>tpm_io_getlocality</b></dt> 
<dd>This function is called when the TPM needs to determine the locality under which a command is supposed to be executed. The implementing function should return the number of the locality by writing it into the <b>localityModifier</b> pointer. <p>This function is expected to return <b>TPM_SUCCESS</b> along with a valid locality number. The program implementing the called function is trusted to manage locality numbers correctly.</p> <p>The default implementation returns 0 as the locality.</p> </dd> 
<dt><b>tpm_io_getphysicalpresence</b></dt> 
<dd>This function is called when the TPM needs to determine whether physical presence has been asserted. The implementing function should write either <b>TRUE</b> or <b>FALSE</b> into the physicalPresence pointer. <p>Upon success this function should return <b>TPM_SUCCESS</b>, a failure code otherwise.</p> <p>The default implementation returns <b>FALSE</b> for physical presence.</p> </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>TPMLIB_MainInit()</b> returns <b>TPM_SUCCESS</b>, an error value otherwise.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>TPM_SUCCESS</b></dt> 
<dd>The function completed successfully.</dd> 
<dt><b>TPM_FAIL</b></dt> 
<dd>General failure.</dd>
</dl>
<p>For a complete list of TPM error codes please consult the include file <b>libtpms/tpm_error.h</b></p> <h2>EXAMPLE</h2>
<pre> #include &lt;libtpms/tpm_types.h&gt;
 #include &lt;libtpms/tpm_library.h&gt;
 #include &lt;libtpms/tpm_error.h&gt;
 static TPM_MODIFIER_INDICATOR locality;
 static TPM_RESULT mytpm_io_init(void)
 {
        return TPM_SUCCESS;
 }
 static TPM_RESULT mytpm_io_getlocality(TPM_MODIFIER_INDICATOR *locModif,
                                        uint32_t tpm_number)
 {
        *locModif = locality;
        return TPM_SUCCESS:
 }
 static TPM_RESULT mytpm_io_getphysicalpresence(TPM_BOOL *physicalPresence,
                                                uint32_t tpm_number)
 {
        *physicalPresence = FALSE;
        return TPM_SUCCESS;
 }
 int main(void) {
     TPM_RESULT res;
     unsigned char *respbuffer;
     uint32_t resp_size;
     uint32_t respbufsize;
     unsigned char *command;
     uint32_t command_size;
     struct libtpms_callbacks cbs = {
         .sizeOfStruct               = sizeof(struct libtpms_callbacks),
         .tpm_nvram_init             = NULL,
         .tpm_nvram_loaddata         = NULL,
         .tpm_nvram_storedata        = NULL,
         .tpm_nvram_deletename       = NULL,
         .tpm_io_init                = mytpm_io_init,
         .tpm_io_getlocality         = mytpm_io_getlocality,
         .tpm_io_getphysicalpresence = mytpm_io_getphysicalpresence,
     };
     [...]
     if (TPMLIB_RegisterCallbacks(&amp;cbs) != TPM_SUCCESS) {
         fprintf(stderr, &quot;Could not register the callbacks.\n&quot;);
         return 1;
     }
     if (TPMLIB_MainInit()) != TPM_SUCCESS) {
         fprintf(stderr, &quot;Could not start the TPM.\n&quot;);
         return 1;
     }
     [...]
     /* build TPM command */
     [...]
     res = TPMLIB_Process(&amp;respbuffer, &amp;resp_size,
                          &amp;respbufsize,
                          command, command_size);
     [...]
     TPMLIB_Terminate();
     return 0;
 }
</pre> <h2>SEE ALSO</h2>
<p><b>TPMLIB_Process</b>(3), <b>TPMLIB_MainInit</b>(3), <b>TPMLIB_Terminate</b>(3), <b>TPMLIB_DecodeBlobs</b>(3)</p>
