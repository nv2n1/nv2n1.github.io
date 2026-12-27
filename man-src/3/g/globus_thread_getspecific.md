---

title: "globus_thread_getspecific(3)"
name: "globus_thread_getspecific"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_thread_getspecific/"
description: "globus_thread_key – Thread-Specific Storage"
---

<p>globus_thread_key – Thread-Specific Storage</p>
<p> <br/> - Thread-Specific Storage.</p>
 <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>int globus_thread_key_create (globus_thread_key_t *key, globus_thread_key_destructor_func_t destructor) Create a key for thread-specific storage. int globus_thread_key_delete (globus_thread_key_t key) Delete a thread-local storage key. void * globus_thread_getspecific (globus_thread_key_t key) Get a thread-specific data value. int globus_thread_setspecific (globus_thread_key_t key, void *value) Set a thread-specific data value.</p><h2>Detailed Description</h2>
<p>Thread-Specific Storage.</p>
<p>The <b>globus_thread_key_t</b> data type acts as a key to thread-specific storage. For each key created by <b>globus_thread_key_create()</b>, each thread may store and retrieve its own value.</p> <h2>Function Documentation</h2> <h3>void * globus_thread_getspecific (<b>globus_thread_key_t</b> key)</h3>
<p>Get a thread-specific data value. The <b>globus_thread_getspecific()</b> function returns the value associated with the thread-specific data key passed as its first parameter. This function returns NULL if the value has not been set by the current thread. The return value is undefined if the key is not valid.</p>
<p><b>Parameters</b></p>
<p><i>key</i> Thread-specific data key to look up.</p>
<p><b>Returns</b></p>
<p>The value passed to a previous call to <b>globus_thread_setspecific()</b> in the current thread for this key.</p> <h3>int globus_thread_key_create (<b>globus_thread_key_t</b> * key, <b>globus_thread_key_destructor_func_t</b> destructor)</h3>
<p>Create a key for thread-specific storage. The <b>globus_thread_key_create()</b> function creates a new key for thread-specific data. The new key will be available for all threads to store a distinct value. If the function pointer <i>destructor</i> is non-NULL, then that function will be invoked when a thread exits that has a non-NULL value associated with the key.</p>

<p><b>Parameters</b></p>
<p><i>key</i> Pointer to be set to the new key.
<br/>
<i>destructor</i> Pointer to a function to call when a thread exits to free the key's value.</p>
<p><b>Returns</b></p>
<p>On success, globus_thread_create_key() will create a new key to thread-local storage and return GLOBUS_SUCCESS. If an error occurs, then the value of <i>key</i> is undefined and globus_thread_create_key() returns an implementation-specific non-zero error value.</p> <h3>int globus_thread_key_delete (<b>globus_thread_key_t</b> key)</h3>
<p>Delete a thread-local storage key. The <b>globus_thread_key_delete()</b> function deletes the key used for a thread-local storage association. The destructor function for this key will no longer be called after this function returns. The behavior of subsequent calls to <b>globus_thread_getspecific()</b> or <b>globus_thread_setspecific()</b> with this key will be undefined.</p>

<p><b>Parameters</b></p>
<p><i>key</i> Key to destroy.</p>
<p><b>Returns</b></p>
<p>On success, <b>globus_thread_key_delete()</b> will delete a thread-local storage key and return GLOBUS_SUCCESS. If an error occurs, then the value of <i>key</i> is undefined and globus_thread_create_key() returns an implementation-specific non-zero error value.</p> <h3>int globus_thread_setspecific (<b>globus_thread_key_t</b> key, void * value)</h3>
<p>Set a thread-specific data value. The <b>globus_thread_setspecific()</b> function associates a thread-specific value with a data key. If the key had a previous value set in the current thread, it is replaced, but the destructor function is not called for the old value.</p>
<p><b>Parameters</b></p>
<p><i>key</i> Thread-specific data key to store.
<br/>
<i>value</i> A pointer to data to store as the thread-specific data for this thread.</p>
<p><b>Returns</b></p>
<p>On success, <b>globus_thread_setspecific()</b> stores value in the thread-specific data for the specified key and returns GLOBUS_SUCCESS. If an error occurs, <b>globus_thread_setspecific()</b> returns an implementation-specific non-zero error code and does not modify the key's value for this thread.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_common from the source code.</p>
