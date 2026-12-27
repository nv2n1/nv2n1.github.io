---
title: "OSSL_DECODER_INSTANCE_get_input_structure(3)"
name: "ossl_decoder_instance_get_input_structure"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_decoder_instance_get_input_structure/"
description: "OSSL_DECODER_CTX, OSSL_DECODER_CTX_new, OSSL_DECODER_settable_ctx_params, OSSL_DECODER_CTX_set_params, OSSL_DECODER_CTX_free, OSSL_DECODER_CTX_set_selection, OSSL_DECODER_CTX_set_input_type, OSSL_DECODER_CTX_set_input_structure, OSSL_DECODER_CTX_add_decoder, OSSL_DECODER_CTX_add_extra, OSSL_DECODER_CTX_get_num_decoders, OSSL_DECODER_INSTANCE, OSSL_DECODER_CONSTRUCT, OSSL_DECODER_CLEANUP, OSSL_DECODER_CTX_set_construct, OSSL_DECODER_CTX_set_construct_data, OSSL_DECODER_CTX_set_cleanup, OSSL_DECODER_CTX_get_construct, OSSL_DECODER_CTX_get_construct_data, OSSL_DECODER_CTX_get_cleanup, OSSL_DECODER_export, OSSL_DECODER_INSTANCE_get_decoder, OSSL_DECODER_INSTANCE_get_decoder_ctx, OSSL_DECODER_INSTANCE_get_input_type, OSSL_DECODER_INSTANCE_get_input_structure – Decoder context routines"
---

<p>OSSL_DECODER_CTX, OSSL_DECODER_CTX_new, OSSL_DECODER_settable_ctx_params, OSSL_DECODER_CTX_set_params, OSSL_DECODER_CTX_free, OSSL_DECODER_CTX_set_selection, OSSL_DECODER_CTX_set_input_type, OSSL_DECODER_CTX_set_input_structure, OSSL_DECODER_CTX_add_decoder, OSSL_DECODER_CTX_add_extra, OSSL_DECODER_CTX_get_num_decoders, OSSL_DECODER_INSTANCE, OSSL_DECODER_CONSTRUCT, OSSL_DECODER_CLEANUP, OSSL_DECODER_CTX_set_construct, OSSL_DECODER_CTX_set_construct_data, OSSL_DECODER_CTX_set_cleanup, OSSL_DECODER_CTX_get_construct, OSSL_DECODER_CTX_get_construct_data, OSSL_DECODER_CTX_get_cleanup, OSSL_DECODER_export, OSSL_DECODER_INSTANCE_get_decoder, OSSL_DECODER_INSTANCE_get_decoder_ctx, OSSL_DECODER_INSTANCE_get_input_type, OSSL_DECODER_INSTANCE_get_input_structure - Decoder context routines</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/decoder.h&gt;
 typedef struct ossl_decoder_ctx_st OSSL_DECODER_CTX;
 OSSL_DECODER_CTX *OSSL_DECODER_CTX_new(void);
 const OSSL_PARAM *OSSL_DECODER_settable_ctx_params(OSSL_DECODER *decoder);
 int OSSL_DECODER_CTX_set_params(OSSL_DECODER_CTX *ctx,
                                 const OSSL_PARAM params[]);
 void OSSL_DECODER_CTX_free(OSSL_DECODER_CTX *ctx);
 int OSSL_DECODER_CTX_set_selection(OSSL_DECODER_CTX *ctx, int selection);
 int OSSL_DECODER_CTX_set_input_type(OSSL_DECODER_CTX *ctx,
                                     const char *input_type);
 int OSSL_DECODER_CTX_set_input_structure(OSSL_DECODER_CTX *ctx,
                                          const char *input_structure);
 int OSSL_DECODER_CTX_add_decoder(OSSL_DECODER_CTX *ctx, OSSL_DECODER *decoder);
 int OSSL_DECODER_CTX_add_extra(OSSL_DECODER_CTX *ctx,
                                OSSL_LIB_CTX *libctx,
                                const char *propq);
 int OSSL_DECODER_CTX_get_num_decoders(OSSL_DECODER_CTX *ctx);
 typedef struct ossl_decoder_instance_st OSSL_DECODER_INSTANCE;
 OSSL_DECODER *
 OSSL_DECODER_INSTANCE_get_decoder(OSSL_DECODER_INSTANCE *decoder_inst);
 void *
 OSSL_DECODER_INSTANCE_get_decoder_ctx(OSSL_DECODER_INSTANCE *decoder_inst);
 const char *
 OSSL_DECODER_INSTANCE_get_input_type(OSSL_DECODER_INSTANCE *decoder_inst);
 OSSL_DECODER_INSTANCE_get_input_structure(OSSL_DECODER_INSTANCE *decoder_inst,
                                           int *was_set);
 typedef int OSSL_DECODER_CONSTRUCT(OSSL_DECODER_INSTANCE *decoder_inst,
                                    const OSSL_PARAM *object,
                                    void *construct_data);
 typedef void OSSL_DECODER_CLEANUP(void *construct_data);
 int OSSL_DECODER_CTX_set_construct(OSSL_DECODER_CTX *ctx,
                                    OSSL_DECODER_CONSTRUCT *construct);
 int OSSL_DECODER_CTX_set_construct_data(OSSL_DECODER_CTX *ctx,
                                         void *construct_data);
 int OSSL_DECODER_CTX_set_cleanup(OSSL_DECODER_CTX *ctx,
                                  OSSL_DECODER_CLEANUP *cleanup);
 OSSL_DECODER_CONSTRUCT *OSSL_DECODER_CTX_get_construct(OSSL_DECODER_CTX *ctx);
 void *OSSL_DECODER_CTX_get_construct_data(OSSL_DECODER_CTX *ctx);
 OSSL_DECODER_CLEANUP *OSSL_DECODER_CTX_get_cleanup(OSSL_DECODER_CTX *ctx);
 int OSSL_DECODER_export(OSSL_DECODER_INSTANCE *decoder_inst,
                         void *reference, size_t reference_sz,
                         OSSL_CALLBACK *export_cb, void *export_cbarg);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>OSSL_DECODER_CTX</b> holds data about multiple decoders, as needed to figure out what the input data is and to attempt to unpack it into one of several possible related results. This also includes chaining decoders, so the output from one can become the input for another. This allows having generic format decoders such as PEM to DER, as well as more specialized decoders like DER to RSA.</p>
<p>The chains may be limited by specifying an input type, which is considered a starting point. This is both considered by <b>OSSL_DECODER_CTX_add_extra()</b>, which will stop adding one more decoder implementations when it has already added those that take the specified input type, and functions like <b>OSSL_DECODER_from_bio</b>(3), which will only start the decoding process with the decoder implementations that take that input type. For example, if the input type is set to &quot;DER&quot;, a PEM to DER decoder will be ignored.</p>
<p>The input type can also be NULL, which means that the caller doesn't know what type of input they have. In this case, <b>OSSL_DECODER_from_bio()</b> will simply try with one decoder implementation after the other, and thereby discover what kind of input the caller gave it.</p>
<p>For every decoding done, even an intermediary one, a constructor provided by the caller is called to attempt to construct an appropriate type / structure that the caller knows how to handle from the current decoding result. The constructor is set with <b>OSSL_DECODER_CTX_set_construct()</b>.</p>
<p><b>OSSL_DECODER_INSTANCE</b> is an opaque structure that contains data about the decoder that was just used, and that may be useful for the constructor. There are some functions to extract data from this type, described further down.</p> <h3>Functions</h3>
<p><b>OSSL_DECODER_CTX_new()</b> creates a new empty <b>OSSL_DECODER_CTX</b>.</p>
<p><b>OSSL_DECODER_settable_ctx_params()</b> returns an <b>OSSL_PARAM</b>(3) array of parameter descriptors.</p>
<p><b>OSSL_DECODER_CTX_set_params()</b> attempts to set parameters specified with an <b>OSSL_PARAM</b>(3) array <i>params</i>. These parameters are passed to all decoders that have been added to the <i>ctx</i> so far. Parameters that an implementation doesn't recognise should be ignored by it.</p>
<p><b>OSSL_DECODER_CTX_free()</b> frees the given context <i>ctx</i>. If the argument is NULL, nothing is done.</p>
<p><b>OSSL_DECODER_CTX_add_decoder()</b> populates the <b>OSSL_DECODER_CTX</b> <i>ctx</i> with a decoder, to be used to attempt to decode some encoded input.</p>
<p><b>OSSL_DECODER_CTX_add_extra()</b> finds decoders that generate input for already added decoders, and adds them as well. This is used to build decoder chains.</p>
<p><b>OSSL_DECODER_CTX_set_selection()</b> sets what the input is expected to contain.</p>
<p><b>OSSL_DECODER_CTX_set_input_type()</b> sets the starting input type. This limits the decoder chains to be considered, as explained in the general description above.</p>
<p><b>OSSL_DECODER_CTX_set_input_structure()</b> sets the name of the structure that the input is expected to have. This may be used to determines what decoder implementations may be used. NULL is a valid input structure, when it's not relevant, or when the decoder implementations are expected to figure it out.</p>
<p><b>OSSL_DECODER_CTX_get_num_decoders()</b> gets the number of decoders currently added to the context <i>ctx</i>.</p>
<p><b>OSSL_DECODER_CTX_set_construct()</b> sets the constructor <i>construct</i>.</p>
<p><b>OSSL_DECODER_CTX_set_construct_data()</b> sets the constructor data that is passed to the constructor every time it's called.</p>
<p><b>OSSL_DECODER_CTX_set_cleanup()</b> sets the constructor data <i>cleanup</i> function. This is called by <b>OSSL_DECODER_CTX_free</b>(3).</p>
<p><b>OSSL_DECODER_CTX_get_construct()</b>, <b>OSSL_DECODER_CTX_get_construct_data()</b> and <b>OSSL_DECODER_CTX_get_cleanup()</b> return the values that have been set by <b>OSSL_DECODER_CTX_set_construct()</b>, <b>OSSL_DECODER_CTX_set_construct_data()</b> and <b>OSSL_DECODER_CTX_set_cleanup()</b> respectively.</p>
<p><b>OSSL_DECODER_export()</b> is a fallback function for constructors that cannot use the data they get directly for diverse reasons. It takes the same decode instance <i>decoder_inst</i> that the constructor got and an object <i>reference</i>, unpacks the object which it refers to, and exports it by creating an <b>OSSL_PARAM</b>(3) array that it then passes to <i>export_cb</i>, along with <i>export_arg</i>.</p> <h3>Constructor</h3>
<p>A <b>OSSL_DECODER_CONSTRUCT</b> gets the following arguments:</p>
<dl> 
<dt><i>decoder_inst</i></dt> 
<dd>The <b>OSSL_DECODER_INSTANCE</b> for the decoder from which the constructor gets its data.</dd> 
<dt><i>object</i></dt> 
<dd>A provider-native object abstraction produced by the decoder. Further information on the provider-native object abstraction can be found in <b>provider-object</b>(7).</dd> 
<dt><i>construct_data</i></dt> 
<dd>The pointer that was set with <b>OSSL_DECODE_CTX_set_construct_data()</b>.</dd>
</dl>
<p>The constructor is expected to return 1 when the data it receives can be constructed, otherwise 0.</p>
<p>These utility functions may be used by a constructor:</p>
<p><b>OSSL_DECODER_INSTANCE_get_decoder()</b> can be used to get the decoder implementation from a decoder instance <i>decoder_inst</i>.</p>
<p><b>OSSL_DECODER_INSTANCE_get_decoder_ctx()</b> can be used to get the decoder implementation's provider context from a decoder instance <i>decoder_inst</i>.</p>
<p><b>OSSL_DECODER_INSTANCE_get_input_type()</b> can be used to get the decoder implementation's input type from a decoder instance <i>decoder_inst</i>.</p>
<p><b>OSSL_DECODER_INSTANCE_get_input_structure()</b> can be used to get the input structure for the decoder implementation from a decoder instance <i>decoder_inst</i>. This may be NULL.</p> <h2>RETURN VALUES</h2>
<p><b>OSSL_DECODER_CTX_new()</b> returns a pointer to a <b>OSSL_DECODER_CTX</b>, or NULL if the context structure couldn't be allocated.</p>
<p><b>OSSL_DECODER_settable_ctx_params()</b> returns an <b>OSSL_PARAM</b>(3) array, or NULL if none is available.</p>
<p><b>OSSL_DECODER_CTX_set_params()</b> returns 1 if all recognised parameters were valid, or 0 if one of them was invalid or caused some other failure in the implementation.</p>
<p><b>OSSL_DECODER_CTX_add_decoder()</b>, <b>OSSL_DECODER_CTX_add_extra()</b>, <b>OSSL_DECODER_CTX_set_cleanup()</b>, <b>OSSL_DECODER_CTX_set_construct()</b>, <b>OSSL_DECODER_CTX_set_construct_data()</b>, <b>OSSL_DECODER_CTX_set_input_structure()</b>, <b>OSSL_DECODER_CTX_set_input_type()</b>, <b>OSSL_DECODER_CTX_set_params()</b>, and <b>OSSL_DECODER_CTX_set_selection()</b> return 1 on success, or 0 on failure. They always fail for decoder contexts created in a frozen state via <b>OSSL_DECODER_CTX_new_for_pkey</b>(3).</p>
<p><b>OSSL_DECODER_CTX_get_construct()</b>, <b>OSSL_DECODER_CTX_get_construct_data()</b> and <b>OSSL_DECODER_CTX_get_cleanup()</b> return the current pointers to the constructor, the constructor data and the cleanup functions, respectively.</p>
<p><b>OSSL_DECODER_CTX_num_decoders()</b> returns the current number of decoders. It returns 0 if <i>ctx</i> is NULL.</p>
<p><b>OSSL_DECODER_export()</b> returns 1 on success, or 0 on failure.</p>
<p><b>OSSL_DECODER_INSTANCE_decoder()</b> returns an <b>OSSL_DECODER</b> pointer on success, or NULL on failure.</p>
<p><b>OSSL_DECODER_INSTANCE_decoder_ctx()</b> returns a provider context pointer on success, or NULL on failure.</p> <h2>SEE ALSO</h2>
<p><b>provider</b>(7), <b>OSSL_DECODER</b>(3), <b>OSSL_DECODER_from_bio</b>(3)</p> <h2>HISTORY</h2>
<p>The functions described here were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
