---
title: "sg_global_unlock(3)"
name: "sg_global_unlock"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sg_global_unlock/"
description: "sg_comp_init, sg_comp_destroy, sg_comp_get_tls, sg_global_lock, sg_global_unlock – managing system statistics delivery"
---

<p>sg_comp_init, sg_comp_destroy, sg_comp_get_tls, sg_global_lock, sg_global_unlock – managing system statistics delivery</p> <h2>SYNOPSIS</h2>
<pre><code>#include "tools.h"
void *get_global_static
(unsigned int id);
sg_error sg_global_lock
(void);
sg_error sg_global_unlock
(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>sg_comp_init</b>() is called by <b>sg_init</b>() to run the initialisation for the globals component and each registered libstatgrab component. This registration is done statically by appending a component initialisation information structure (instance-of sg_comp_info) to the comp_info list in <i>src/libstatgrab/globals.c</i>. The instance of sg_comp_info is usually defined by using one of <b>EASY_COMP_SETUP</b>() or <b>EXTENDED_COMP_SETUP</b>(), respectively.</p>
<p><b>sg_comp_destroy</b>() is called by <b>sg_shutdown</b>() to destroy all global resources, eg. translation tables for device names or compiled regular expressions to match path names etc. Statistics resources are managed somewhere else and are freed (conceptually and usually) before <b>sg_comp_destroy</b>() is invoked.</p>
<p><b>sg_comp_get_tls</b>() is the internal function to access the thread local storage (formerly static globals) of the component. Usually it's easier to rely on the encapsulating macro <b>GLOBAL_GET_TLS</b>().</p> <h2>NOTES</h2>
<p>Delivering system statistics is the job of libstatgrab, managing the delivery is the job of the globals component. To fulfil this job, the components to manage must be prepared:</p>
<dl> 
<dt>1.</dt> 
<dd>declare component's global and TLS data structure (probably only on paper, not in code)</dd> 
<dt>2.</dt> 
<dd>define global initialisation, thread destruction and process destruction functions (if required by 1.)</dd> 
<dt>3.</dt> 
<dd>define component information structure using <b>*_COMP_SETUP</b>()</dd> 
<dt>4.</dt> 
<dd>define component accessors using one or more of <p><b>EASY_COMP_ACCESS</b>() <br/> <b>EASY_COMP_DIFF</b>() <br/> <b>MULTI_COMP_ACCESS</b>() <br/> <b>MULTI_COMP_DIFF</b>()</p> </dd>
</dl>
<p>When having done these steps, a new component delivering new statistics is born and needs to be &quot;announced&quot;. Assuming the component is named <i>cpu</i>, append the line { &amp;sg_cpu_init, 0 } to above named comp_info list.</p>
<p>Component initialisation information in detail:</p>

<pre>typedef sg_error (*comp_global_init_function)(unsigned id);
typedef void (*comp_global_destroy_function)(void);
typedef void (*comp_global_cleanup_function)(void *);
struct sg_comp_status {
        sg_error init_error;
};
struct sg_comp_init {
        comp_global_init_function init_fn;
        comp_global_destroy_function destroy_fn;
        comp_global_cleanup_function cleanup_fn;
        size_t static_buf_size;
#if defined(ENABLE_THREADS) &amp;&amp; defined(HAVE_PTHREAD)
        const char **required_locks;
#endif
        struct sg_comp_status *status;
};
      </pre>
<p>Components which do not need something special can rely on <b>EASY_COMP_SETUP</b>():</p>
<p><b>Initialising memory component</b></p>

<pre>EASY_COMP_SETUP(mem,1,NULL);
        </pre>
<p>When own initialisation is needed, doing it is a bit more complex:</p>
<p><b>Initialising network component</b></p>

<pre>#define SG_NETWORK_IO_NOW_IDX	0
#define SG_NETWORK_IO_DIFF_IDX	1
#define SG_NETWORK_IFACE_IDX	2
#define SG_NETWORK_MAX_IDX	3
EXTENDED_COMP_SETUP(network,SG_NETWORK_MAX_IDX,NULL);
#ifdef LINUX
static regex_t network_io_rx;
#define RX_MATCH_COUNT (8+1)
#endif
sg_error
sg_network_init_comp(unsigned id) {
        GLOBAL_SET_ID(network,id);
#ifdef LINUX
        if( regcomp( &amp;network_io_rx, ..., REG_EXTENDED)!=0) {
                return sg_set_error(SG_ERROR_PARSE, NULL);
        }
#endif
        return SG_ERROR_NONE;
}
void
sg_network_destroy_comp(void) {
#ifdef LINUX
        regfree(&amp;network_io_rx);
#endif
}
EASY_COMP_CLEANUP_FN(network,SG_NETWORK_MAX_IDX)
        </pre> <h3>MACROS TO WORK WITH THE COMPONENT MANAGER</h3>
<p>To simplify working with the component management functions, some preprocessor macros are available. They are shown here as if they were functions to ease understanding.</p>
<p> <br/> void <b>DEFAULT_INIT_COMP</b> <br/> (identifier <i>comp</i>, <i>...</i>); <br/>
</p>
<p> <br/> void <b>EASY_COMP_SETUP</b> <br/> (identifier <i>comp</i>, size_t <i>nvect</i>, <i>...</i>); <br/>
</p>
<p> <br/> void <b>EXTENDED_COMP_SETUP</b> <br/> (identifier <i>comp</i>, size_t <i>nvect</i>, <i>...</i>); <br/>
</p>
<p> <br/> void <b>GLOBAL_SET_ID</b> <br/> (identifier <i>comp</i>, unsigned int <i>id</i>); <br/>
</p>
<p> <br/> struct sg_##comp##_glob *<b>GLOBAL_GET_TLS</b> <br/> (identifier <i>comp</i>); <br/>
</p>
<p> <br/> void <b>EASY_COMP_INIT_FN</b> <br/> (identifier <i>comp</i>); <br/>
</p>
<p> <br/> void <b>EASY_COMP_DESTROY_FN</b> <br/> (identifier <i>comp</i>); <br/>
</p>
<p> <br/> void <b>EASY_COMP_CLEANUP_FN</b> <br/> (identifier <i>comp</i>, size_t <i>nvect</i>); <br/>
</p>
<p> <br/> void <b>EASY_COMP_ACCESS</b> <br/> (identifier <i>fn</i>, identifier <i>comp</i>, identifier <i>stat</i>, size_t <i>idx</i>); <br/>
</p>
<p> <br/> void <b>MULTI_COMP_ACCESS</b> <br/> (identifier <i>fn</i>, identifier <i>comp</i>, identifier <i>stat</i>, size_t <i>idx</i>); <br/>
</p>
<p> <br/> void <b>EASY_COMP_DIFF</b> <br/> (identifier <i>fn</i>, identifier <i>getfn</i>, identifier <i>comp</i>, identifier <i>stat</i>, size_t <i>diffidx</i>, size_t <i>nowidx</i>); <br/>
</p>
<p> <br/> void <b>MULTI_COMP_DIFF</b> <br/> (identifier <i>fn</i>, identifier <i>getfn</i>, identifier <i>comp</i>, identifier <i>stat</i>, size_t <i>diffidx</i>, size_t <i>nowidx</i>); <br/>
</p>
<p><b>EASY_COMP_SETUP</b>() cares about anything to be automatically done for instantiating a component information structure for the specified component comp. The created TLS storage structure will hold nvect pointer elements and that's it. All initialisation, destruction and cleanup-routines are created as needed using <b>EASY_COMP_INIT_FN</b>(), <b>EASY_COMP_DESTROY_FN</b>() and <b>EASY_COMP_CLEANUP_FN</b>(). After the amount of required vector pointers to be stored the list of required mutexes must be specified, finished with a NULL pointer.</p>
<p><b>EXTENDED_COMP_SETUP</b>() cares about anything to be automatically done for instantiating an component information structure for the specified component comp but the required definition of the initialisation, destruction and cleanup routines. The created TLS storage structure will hold nvect pointer elements and that's it. After the amount of required vector pointers to be stored, the list of required mutexes must be specified, finished with a NULL pointer. All standard routines can be created semi-automatically using <b>EASY_COMP_INIT_FN</b>(), <b>EASY_COMP_DESTROY_FN</b>() and <b>EASY_COMP_CLEANUP_FN</b>().</p>
<p><b>DEFAULT_INIT_COMP</b>() just declares the prototypes for the initialisation, destruction and cleanup routines, defines the initialisation status buffer, lock-names list and finally fills the component initialisation structure. Use this when your TLS storage contains not only vector pointers.</p>
<p><b>GLOBAL_GET_TLS</b>() returns the pointer to the component's <i>thread local storage</i>.</p>
<p><b>GLOBAL_SET_ID</b>() stores the component identifier, required eg. to access its TLS.</p>
<p><b>EASY_COMP_INIT_FN</b>() defines a default component initialisation routine. It stores the component identifier and returns with SG_ERROR_NONE.</p>
<p><b>EASY_COMP_DESTROY_FN</b>() defines a default component destructor, called at the end of the entire process (or when the last <b>sg_shutdown</b>() is called). The default destructor does nothing and usually an individual initialisation routine requires an individual destructor, too.</p>
<p><b>EASY_COMP_CLEANUP_FN</b>() defines a default TLS cleanup routine, always called when a thread ends to free vectors held in <i>thread local storage</i>.</p>
<p><b>EASY_COMP_ACCESS</b>() defines accessors to a specific statistic containing one element provided by the component: the functions <b>fn</b>() and the <b>fn##_r</b>(). The following function must exists: <br/> sg_error <b>fn##_int</b> <br/> (sg_vector *<i>name##_vect</i>); <br/> It accesses the vector idx from TLS of component comp and returns sg_##name##_stats. It manages all standard things like memory and error management, return value etc.</p>
<p><b>EASY_COMP_DIFF</b>() returns the difference between the two statistic collection runs. The variant dealing with statgrab owned statistics return the difference between the content currently in the vector specified by nowidx and the resulting vector of <b>getfn</b>(). The result is stored in the vector diffidx. If there is no current result, simply the result of <b>getfn</b>() is returned.</p>
<p><b>MULTI_COMP_ACCESS</b>() defines accessors to a specific statistic containing 0..n elements provided by the component: the functions <b>fn</b>() and the <b>fn##_r</b>(). The following function must exists: <br/> sg_error <b>fn##_int</b> <br/> (sg_vector **<i>name##_vect</i>); <br/> It accesses the vector idx from TLS of component comp and returns sg_##name##_stats. It manages all standard things like memory and error anagement, return values, entries update, etc.</p>
<p><b>MULTI_COMP_DIFF</b>() does the same as <b>EASY_COMP_DIFF</b>() but for vectors with more than one element.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libstatgrab/">libstatgrab</a></b>(3) <b>sg_intro</b>(3) <b>sg_set_error</b>(3) <b>sg_comp_init</b>(3) <b>sg_vector_create</b>(3)</p> <h2>WEBSITE</h2>
<p>⟨https://libstatgrab.org/⟩</p>
