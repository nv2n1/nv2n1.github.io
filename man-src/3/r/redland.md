---
title: "redland(3)"
name: "redland"
section: "3"
letter: "r"
url: "/docs/linux/man/3-redland/"
description: "redland – Resource Description Framework (RDF) Library"
---

<p>redland – Resource Description Framework (RDF) Library</p> <h2>VERSION</h2>
<p>1.0.16</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;redland.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>redland</b> is a library providing support for the Resource Description Framework (RDF) written in ANSI C with APIs in several other languages.</p>
<p>This manual page lists most of the redland public API functions but does not claim to be a complete summary of the entire API. For the complete API with full details of the function interface, see the HTML API documentation either on the Redland web site at &lt;http://librdf.org/&gt; or with the software release in the docs/api directory.</p> <h2>FUNCTIONS</h2>
<p>The functions defined by <b>redland</b> are all defined with the &quot;librdf_&quot; prefix</p> <h3>class world</h3>
<dl> 
<dt>librdf_world* <b>librdf_new_world</b>(<i>void</i>)</dt> 
 
<dt>void <b>librdf_free_world</b>(librdf_world* <i>world</i>)</dt> 
 
<dt>void <b>librdf_world_open</b>(librdf_world* <i>world</i>)</dt> 
 
<dt>void <b>librdf_world_set_error</b>(librdf_world* <i>world</i>, void* <i>user_data</i>, void (*<i>error_fn</i>)(void* <i>user_data</i>, const char* <i>msg</i>, ...))</dt> 
 
<dt>void <b>librdf_world_set_warning</b>(librdf_world* <i>world</i>, void* <i>user_data</i>, void (*<i>warning_fn</i>)(void* <i>user_data</i>, const char* <i>msg</i>, ...))</dt> 
 
<dt>void <b>librdf_world_set_digest</b>(librdf_world*, const char* <i>name</i>)</dt> 
 
<dt>void <b>librdf_world_set_uris_hash</b>(librdf_world* <i>world</i>, librdf_hash* <i>uris_hash</i>)</dt> 
 
<dt>const char* <b>librdf_world_get_feature</b>(librdf_world* <i>world</i>, librdf_uri* <i>feature</i>)</dt> 
 
<dt>int <b>librdf_world_set_feature</b>(librdf_world* <i>world</i>, librdf_uri* <i>feature</i>, const char* <i>value</i>)</dt> 

</dl> <h3>class iterator</h3>
<dl> 
<dt>librdf_iterator* <b>librdf_new_iterator</b>(librdf_world* <i>world</i>, void* <i>context</i>, int (*<i>is_end</i>)(void*), void* (*<i>get_next</i>)(void*), void (*<i>finished</i>)(void*))</dt> 
 
<dt>void <b>librdf_free_iterator</b>(librdf_iterator*)</dt> 
 
<dt>int <b>librdf_iterator_end</b>(librdf_iterator* <i>iterator</i>)</dt> 
 
<dt>int <b>librdf_iterator_finished</b>(librdf_iterator* <i>iterator</i>)</dt> 
 
<dt>int <b>librdf_iterator_next</b>(librdf_iterator* <i>iterator</i>)</dt> 
 
<dt>void* <b>librdf_iterator_get_object</b>(librdf_iterator* <i>iterator</i>)</dt> 
 
<dt>void* <b>librdf_iterator_get_context</b>(librdf_iterator* <i>iterator</i>)</dt> 
 
<dt>void* <b>librdf_iterator_get_key</b>(librdf_iterator* <i>iterator</i>)</dt> 
 
<dt>void* <b>librdf_iterator_get_value</b>(librdf_iterator* <i>iterator</i>)</dt> 
 
<dt>int <b>librdf_iterator_add_map</b>(librdf_iterator* <i>iterator</i>, void* (*<i>fn</i>)(void* <i>context</i>, void* <i>item</i>), void* <i>context</i>)</dt> 
 
<dt>void* <b>librdf_iterator_map_remove_duplicate_nodes</b>(void* <i>item</i>, void* <i>user_data</i>)</dt> 

</dl> <h3>class digest</h3>
<dl> 
<dt>void <b>librdf_digest_register_factory</b>(librdf_world* <i>world</i>, const char* <i>name</i>, void (*<i>factory</i>) (librdf_digest_factory*))</dt> 
 
<dt>librdf_digest_factory* <b>librdf_get_digest_factory</b>(librdf_world* <i>world</i>, const char* <i>name</i>)</dt> 
 
<dt>librdf_digest* <b>librdf_new_digest</b>(librdf_world* <i>world</i>, char* <i>name</i>)</dt> 
 
<dt>librdf_digest* <b>librdf_new_digest_from_factory</b>(librdf_world* <i>world</i>, librdf_digest_factory* <i>factory</i>)</dt> 
 
<dt>void <b>librdf_free_digest</b>(librdf_digest* <i>digest</i>)</dt> 
 
<dt>void <b>librdf_digest_init</b>(librdf_digest* <i>digest</i>)</dt> 
 
<dt>void <b>librdf_digest_update</b>(librdf_digest* <i>digest</i>, unsigned char* <i>buf</i>, size_t <i>length</i>)</dt> 
 
<dt>void <b>librdf_digest_final</b>(librdf_digest* <i>digest</i>)</dt> 
 
<dt>void* <b>librdf_digest_get_digest</b>(librdf_digest* <i>digest</i>)</dt> 
 
<dt>char* <b>librdf_digest_to_string</b>(librdf_digest* <i>digest</i>)</dt> 
 
<dt>void <b>librdf_digest_print</b>(librdf_digest* <i>digest</i>, FILE* <i>fh</i>)</dt> 

</dl> <h3>class uri</h3>
<dl> 
<dt>librdf_uri* <b>librdf_new_uri</b>(librdf_world* <i>world</i>, const unsigned char * <i>string</i>)</dt> 
 
<dt>librdf_uri* <b>librdf_new_uri_from_uri</b>(librdf_uri* <i>uri</i>)</dt> 
 
<dt>librdf_uri* <b>librdf_new_uri_from_uri_local_name</b>(librdf_uri* <i>uri</i>, const unsigned char* <i>local_name</i>)</dt> 
 
<dt>void <b>librdf_free_uri</b>(librdf_uri* <i>uri</i>)</dt> 
 
<dt>unsigned char* <b>librdf_uri_as_string</b>(librdf_uri* <i>uri</i>)</dt> 
 
<dt>unsigned char* <b>librdf_uri_as_counted_string</b>(librdf_uri* <i>uri</i>, size_t* <i>len_p</i>)</dt> 
 
<dt>librdf_digest* <b>librdf_uri_get_digest</b>(librdf_uri* <i>uri</i>)</dt> 
 
<dt>void librdf_uri_print&gt;(librdf_uri* <i>uri</i>, FILE* <i>fh</i>)</dt> 
 
<dt>unsigned char* <b>librdf_uri_to_string</b>(librdf_uri* <i>uri</i>)</dt> 
 
<dt>unsigned char* <b>librdf_uri_to_counted_string</b>(librdf_uri* <i>uri</i>, size_t* <i>len_p</i>)</dt> 
 
<dt>int <b>librdf_uri_equals</b>(librdf_uri* <i>first_uri</i>, librdf_uri* <i>second_uri</i>)</dt> 
 
<dt>int <b>librdf_uri_is_file_uri</b>(librdf_uri* <i>uri</i>)</dt> 
 
<dt>const char* <b>librdf_uri_to_filename</b>(librdf_uri* <i>uri</i>)</dt> 
 
<dt>librdf_uri* <b>librdf_new_uri_normalised_to_base</b>(const unsigned char* <i>uri_string</i>, librdf_uri* <i>source_uri</i>, librdf_uri* <i>base_uri</i>)</dt> 
 
<dt>librdf_uri* <b>librdf_new_uri_relative_to_base</b>(librdf_uri* <i>base_uri</i>, const unsigned char* <i>uri_string</i>)</dt> 
 
<dt>librdf_uri* <b>librdf_new_uri_from_filename</b>(librdf_world* <i>world</i>, const char* <i>filename</i>)</dt> 

</dl> <h3>class node</h3>
<dl> 
<dt>librdf_node* <b>librdf_new_node</b>(librdf_world* <i>world</i>)</dt> 
 
<dt>librdf_node* <b>librdf_new_node_from_uri_string</b>(librdf_world* <i>world</i>, const char* <i>string</i>)</dt> 
 
<dt>librdf_node* <b>librdf_new_node_from_uri</b>(librdf_world* <i>world</i>, librdf_uri* <i>uri</i>)</dt> 
 
<dt>librdf_node* <b>librdf_new_node_from_uri_local_name</b>(librdf_world* <i>world</i>, librdf_uri* <i>uri</i>, const char* <i>local_name</i>)</dt> 
 
<dt>librdf_node* <b>librdf_new_node_from_normalised_uri_string</b>(librdf_world* <i>world</i>, const char* <i>uri_string</i>, librdf_uri* <i>source_uri</i>, librdf_uri* <i>base_uri</i>)</dt> 
 
<dt>librdf_node* <b>librdf_new_node_from_literal</b>(librdf_world* <i>world</i>, const char* <i>string</i>, const char* <i>xml_language</i>, int <i>xml_space</i>, int <i>is_wf_xml</i>)</dt> 
 
<dt>librdf_node* <b>librdf_new_node_from_typed_literal</b>(librdf_world* <i>world</i>, const unsigned char* <i>string</i>, const char* <i>xml_language</i>, librdf_uri* <i>datatype_uri</i>)</dt> 
 
<dt>librdf_node* <b>librdf_new_node_from_blank_identifier</b>(librdf_world* <i>world</i>, const unsigned char* <i>identifier</i>)</dt> 
 
<dt>librdf_node* <b>librdf_new_node_from_node</b>(librdf_node* <i>node</i>)</dt> 
 
<dt>void <b>librdf_node_init</b>(librdf_world* <i>world</i>, librdf_node* <i>node</i>)</dt> 
 
<dt>void <b>librdf_free_node</b>(librdf_node* <i>r</i>)</dt> 
 
<dt>librdf_uri* <b>librdf_node_get_uri</b>(librdf_node* <i>node</i>)</dt> 
 
<dt>librdf_node_type <b>librdf_node_get_type</b>(librdf_node* <i>node</i>)</dt> 
 
<dt>unsigned char* <b>librdf_node_get_literal_value</b>(librdf_node* <i>node</i>)</dt> 
 
<dt>unsigned char* <b>librdf_node_get_literal_value_as_counted_string</b>(librdf_node* <i>node</i>, size_t* <i>len_p</i>)</dt> 
 
<dt>char* <b>librdf_node_get_literal_value_as_latin1</b>(librdf_node* <i>node</i>)</dt> 
 
<dt>char* <b>librdf_node_get_literal_value_language</b>(librdf_node* <i>node</i>)</dt> 
 
<dt>int <b>librdf_node_get_literal_value_is_wf_xml</b>(librdf_node* <i>node</i>)</dt> 
 
<dt>librdf_uri* <b>librdf_node_get_literal_value_datatype_uri</b>(librdf_node* <i>node</i>)</dt> 
 
<dt>int <b>librdf_node_get_li_ordinal</b>(librdf_node* <i>node</i>)</dt> 
 
<dt>unsigned char* <b>librdf_node_get_blank_identifier</b>(librdf_node* <i>node</i>)</dt> 
 
<dt>int <b>librdf_node_is_resource</b>(librdf_node* <i>node</i>)</dt> 
 
<dt>int <b>librdf_node_is_literal</b>(librdf_node* <i>node</i>)</dt> 
 
<dt>int <b>librdf_node_is_blank</b>(librdf_node* <i>node</i>)</dt> 
 
<dt>librdf_digest* <b>librdf_node_get_digest</b>(librdf_node* <i>node</i>)</dt> 
 
<dt>size_t <b>librdf_node_encode</b>(librdf_node* <i>node</i>, unsigned char* <i>buffer</i>, size_t <i>length</i>)</dt> 
 
<dt>size_t <b>librdf_node_decode</b>(librdf_node* <i>node</i>, unsigned char* <i>buffer</i>, size_t <i>length</i>)</dt> 
 
<dt>unsigned char* <b>librdf_node_to_string</b>(librdf_node* <i>node</i>)</dt> 
 
<dt>unsigned char* <b>librdf_node_to_counted_string</b>(librdf_node* <i>node</i>, size_t* <i>len_p</i>)</dt> 
 
<dt>void <b>librdf_node_print</b>(librdf_node* <i>node</i>, FILE* <i>fh</i>)</dt> 
 
<dt>int <b>librdf_node_equals</b>(librdf_node* <i>first_node</i>, librdf_node* <i>second_node</i>)</dt> 

</dl> <h3>class concepts</h3>
<p>The library provides macros for all of the RDF and RDFS concepts - nodes and URIs. For example, &quot;LIBRDF_MS_Alt&quot; for the librdf_node for the rdf:Alt concept and &quot;LIBRDF_MS_Alt_URI&quot; for the librdf_uri for the URI reference of rdf:Alt.</p>
<p>&quot;LIBRDF_URI_RDF_MS&quot; and &quot;LIBRDF_URI_RDF_SCHEMA&quot; provide the librdf_uri objects for the RDF and RDFS namespace URIs. They must be copied using <b>librdf_new_uri_from_uri</b> to be shared correctly.</p>
<dl> 
<dt>void <b>librdf_get_concept_by_name</b>(librdf_world* <i>world</i>, int <i>is_ms</i>, const char* <i>name</i>, librdf_uri **<i>uri_p</i>, librdf_node **<i>node_p</i>)</dt> 

</dl> <h3>class statement</h3>
<dl> 
<dt>librdf_statement* <b>librdf_new_statement</b>(librdf_world* <i>world</i>)</dt> 
 
<dt>librdf_statement* <b>librdf_new_statement_from_statement</b>(librdf_statement* <i>statement</i>)</dt> 
 
<dt>librdf_statement* <b>librdf_new_statement_from_nodes</b>(librdf_world* <i>world</i>, librdf_node* <i>subject</i>, librdf_node* <i>predicate</i>, librdf_node* <i>object</i>)</dt> 
 
<dt>void <b>librdf_statement_init</b>(librdf_world* <i>world</i>, librdf_statement* <i>statement</i>)</dt> 
 
<dt>void <b>librdf_statement_clear</b>(librdf_statement* <i>statement</i>)</dt> 
 
<dt>void <b>librdf_free_statement</b>(librdf_statement* <i>statement</i>)</dt> 
 
<dt>librdf_node* <b>librdf_statement_get_subject</b>(librdf_statement* <i>statement</i>)</dt> 
 
<dt>void <b>librdf_statement_set_subject</b>(librdf_statement* <i>statement</i>, librdf_node* <i>subject</i>)</dt> 
 
<dt>librdf_node* <b>librdf_statement_get_predicate</b>(librdf_statement* <i>statement</i>)</dt> 
 
<dt>void <b>librdf_statement_set_predicate</b>(librdf_statement* <i>statement</i>, librdf_node* <i>predicate</i>)</dt> 
 
<dt>librdf_node* <b>librdf_statement_get_object</b>(librdf_statement* <i>statement</i>)</dt> 
 
<dt>void <b>librdf_statement_set_object</b>(librdf_statement* <i>statement</i>, librdf_node* <i>object</i>)</dt> 
 
<dt>int <b>librdf_statement_is_complete</b>(librdf_statement* <i>statement</i>)</dt> 
 
<dt>char* <b>librdf_statement_to_string</b>(librdf_statement* <i>statement</i>)</dt> 
 
<dt>void <b>librdf_statement_print</b>(librdf_statement* <i>statement</i>, FILE* <i>fh</i>)</dt> 
 
<dt>int <b>librdf_statement_equals</b>(librdf_statement* <i>statement1</i>, librdf_statement* <i>statement2</i>)</dt> 
 
<dt>int <b>librdf_statement_match</b>(librdf_statement* <i>statement</i>, librdf_statement* <i>partial_statement</i>)</dt> 
 
<dt>size_t <b>librdf_statement_encode</b>(librdf_statement* <i>statement</i>, unsigned char* <i>buffer</i>, size_t <i>length</i>)</dt> 
 
<dt>size_t <b>librdf_statement_encode_parts</b>(librdf_statement* <i>statement</i>, unsigned char* <i>buffer</i>, size_t <i>length</i>, librdf_statement_part <i>fields</i>)</dt> 
 
<dt>size_t <b>librdf_statement_decode</b>(librdf_statement* <i>statement</i>, unsigned char* <i>buffer</i>, size_t <i>length</i>)</dt> 
 
<dt>size_t <b>librdf_statement_decode_parts</b>(librdf_statement* <i>statement</i>, librdf_node** <i>context_node</i>, unsigned char* <i>buffer</i>, size_t <i>length</i>)</dt> 

</dl> <h3>class model</h3>
<dl> 
<dt>librdf_model* <b>librdf_new_model</b>(librdf_world* <i>world</i>, librdf_storage* <i>storage</i>, char* <i>options_string</i>)</dt> 
 
<dt>librdf_model* <b>librdf_new_model_with_options</b>(librdf_world* <i>world</i>, librdf_storage* <i>storage</i>, librdf_hash* <i>options</i>)</dt> 
 
<dt>librdf_model* <b>librdf_new_model_from_model</b>(librdf_model* <i>model</i>)</dt> 
 
<dt>void <b>librdf_free_model</b>(librdf_model* <i>model</i>)</dt> 
 
<dt>int <b>librdf_model_size</b>(librdf_model* <i>model</i>)</dt> 
 
<dt>int <b>librdf_model_add</b>(librdf_model* <i>model</i>, librdf_node* <i>subject</i>, librdf_node* <i>predicate</i>, librdf_node* <i>object</i>)</dt> 
 
<dt>int <b>librdf_model_add_string_literal_statement</b>(librdf_model* <i>model</i>, librdf_node* <i>subject</i>, librdf_node* <i>predicate</i>, char* <i>string</i>, char* <i>xml_language</i>, int <i>xml_space</i>, int <i>is_wf_xml</i>)</dt> 
 
<dt>int <b>librdf_model_add_typed_literal_statement</b>(librdf_model* <i>model</i>, librdf_node* <i>subject</i>, librdf_node* <i>predicate</i>, const unsigned char* <i>string</i>, char* <i>xml_language</i>, librdf_uri* <i>datatype_uri</i>)</dt> 
 
<dt>int <b>librdf_model_add_statement</b>(librdf_model* <i>model</i>, librdf_statement* <i>statement</i>)</dt> 
 
<dt>int <b>librdf_model_add_statements</b>(librdf_model* <i>model</i>, librdf_stream* <i>statement_stream</i>)</dt> 
 
<dt>int <b>librdf_model_remove_statement</b>(librdf_model* <i>model</i>, librdf_statement* <i>statement</i>)</dt> 
 
<dt>int <b>librdf_model_contains_statement</b>(librdf_model* <i>model</i>, librdf_statement* <i>statement</i>)</dt> 
 
<dt>int <b>librdf_model_has_arc_in</b>(librdf_model* <i>model</i>, librdf_node* <i>node</i>, librdf_node* <i>property</i>)</dt> 
 
<dt>int <b>librdf_model_has_arc_out</b>(librdf_model* <i>model</i>, librdf_node* <i>node</i>, librdf_node* <i>property</i>)</dt> 
 
<dt>librdf_stream* <b>librdf_model_as_stream</b>(librdf_model* <i>model</i>)</dt> 
 
<dt>librdf_stream* <b>librdf_model_find_statements</b>(librdf_model* <i>model</i>, librdf_statement* <i>statement</i>)</dt> 
 
<dt>librdf_stream* <b>librdf_model_find_statements_in_context</b>(librdf_model* <i>model</i>, librdf_statement* <i>statement</i>, librdf_node* <i>context_node</i>)</dt> 
 
<dt>librdf_stream* <b>librdf_model_find_statements_with_options</b>(librdf_model* <i>model</i>, librdf_statement* <i>statement</i>, librdf_node* <i>context_node</i>, librdf_hash* <i>options</i>)</dt> 
 
<dt>librdf_iterator* <b>librdf_model_get_contexts</b>(librdf_model* <i>model</i>)</dt> 
 
<dt>librdf_iterator* <b>librdf_model_get_sources</b>(librdf_model* <i>model</i>, librdf_node* <i>arc</i>, librdf_node* <i>target</i>)</dt> 
 
<dt>librdf_iterator* <b>librdf_model_get_arcs</b>(librdf_model* <i>model</i>, librdf_node* <i>source</i>, librdf_node* <i>target</i>)</dt> 
 
<dt>librdf_iterator* <b>librdf_model_get_targets</b>(librdf_model* <i>model</i>, librdf_node* <i>source</i>, librdf_node* <i>arc</i>)</dt> 
 
<dt>librdf_node* <b>librdf_model_get_source</b>(librdf_model* <i>model</i>, librdf_node* <i>arc</i>, librdf_node* <i>target</i>)</dt> 
 
<dt>librdf_node* <b>librdf_model_get_arc</b>(librdf_model* <i>model</i>, librdf_node* <i>source</i>, librdf_node* <i>target</i>)</dt> 
 
<dt>librdf_node* <b>librdf_model_get_target</b>(librdf_model* <i>model</i>, librdf_node* <i>source</i>, librdf_node* <i>arc</i>)</dt> 
 
<dt>librdf_iterator* <b>librdf_model_get_arcs_in</b>(librdf_model* <i>model</i>, librdf_node* <i>node</i>)</dt> 
 
<dt>librdf_iterator* <b>librdf_model_get_arcs_out</b>(librdf_model* <i>model</i>, librdf_node* <i>node</i>)</dt> 
 
<dt>int <b>librdf_model_add_submodel</b>(librdf_model* <i>model</i>, librdf_model* <i>sub_model</i>)</dt> 
 
<dt>int <b>librdf_model_remove_submodel</b>(librdf_model* <i>model</i>, librdf_model* <i>sub_model</i>)</dt> 
 
<dt>void <b>librdf_model_print</b>(librdf_model* <i>model</i>, FILE* <i>fh</i>)</dt> 
 
<dt>int <b>librdf_model_context_add_statement</b>(librdf_model* <i>model</i>, librdf_node* <i>context</i>, librdf_statement* <i>statement</i>)</dt> 
 
<dt>int <b>librdf_model_context_add_statements</b>(librdf_model* <i>model</i>, librdf_node* <i>context</i>, librdf_stream* <i>stream</i>)</dt> 
 
<dt>int <b>librdf_model_context_remove_statement</b>(librdf_model* <i>model</i>, librdf_node* <i>context</i>, librdf_statement* <i>statement</i>)</dt> 
 
<dt>int <b>librdf_model_context_remove_statements</b>(librdf_model* <i>model</i>, librdf_node* <i>context</i>)</dt> 
 
<dt>librdf_stream* <b>librdf_model_context_as_stream</b>(librdf_model* <i>model</i>, librdf_node* <i>context</i>)</dt> 
 
<dt>librdf_stream* <b>librdf_model_query</b>(librdf_model* <i>model</i>, librdf_query* <i>query</i>)</dt> 
 
<dt>librdf_stream* <b>librdf_model_query_string</b>(librdf_model* <i>model</i>, const char* <i>name</i>, librdf_uri* <i>uri</i>, const unsigned char* <i>query_string</i>)</dt> 
 
<dt>void <b>librdf_model_sync</b>(librdf_model* <i>model</i>)</dt> 
 
<dt>librdf_storage* <b>librdf_model_get_storage</b>(librdf_model* <i>model</i>)</dt> 
 
<dt>librdf_node* <b>librdf_model_get_feature</b>(librdf_model* <i>model</i>, librdf_uri* <i>feature</i>) =item int <b>librdf_model_set_feature</b>(librdf_model* <i>model</i>, librdf_uri* <i>feature</i>, librdf_node* <i>value</i>)</dt> 

</dl> <h3>class storage</h3>
<dl> 
<dt>void <b>librdf_storage_register_factory</b>(const char* <i>name</i>, void (*<i>factory</i>) (librdf_storage_factory*))</dt> 
 
<dt>librdf_storage* <b>librdf_new_storage</b>(librdf_world* <i>world</i>, char* <i>storage_name</i>, char* <i>name</i>, char* <i>options_string</i>)</dt> 
 
<dt>librdf_storage* <b>librdf_new_storage_with_options</b>(librdf_world* <i>world</i>, char* <i>storage_name</i>, char* <i>name</i>, librdf_hash* <i>options</i>)</dt> 
 
<dt>librdf_storage* <b>librdf_new_storage_from_storage</b>(librdf_storage* <i>old_storage</i>)</dt> 
 
<dt>librdf_storage* <b>librdf_new_storage_from_factory</b>(librdf_world* <i>world</i>, librdf_storage_factory* <i>factory</i>, char* <i>name</i>, librdf_hash* <i>options</i>)</dt> 
 
<dt>void <b>librdf_free_storage</b>(librdf_storage* <i>storage</i>)</dt> 
 
<dt>int <b>librdf_storage_open</b>(librdf_storage* <i>storage</i>, librdf_model* <i>model</i>)</dt> 
 
<dt>int <b>librdf_storage_close</b>(librdf_storage* <i>storage</i>)</dt> 
 
<dt>int <b>librdf_storage_get</b>(librdf_storage* <i>storage</i>, void* <i>key</i>, size_t <i>key_len</i>, void **<i>value</i>, size_t* <i>value_len</i>, unsigned int <i>flags</i>)</dt> 
 
<dt>int <b>librdf_storage_size</b>(librdf_storage* <i>storage</i>)</dt> 
 
<dt>int <b>librdf_storage_add_statement</b>(librdf_storage* <i>storage</i>, librdf_statement* <i>statement</i>)</dt> 
 
<dt>int <b>librdf_storage_add_statements</b>(librdf_storage* <i>storage</i>, librdf_stream* <i>statement_stream</i>)</dt> 
 
<dt>int <b>librdf_storage_remove_statement</b>(librdf_storage* <i>storage</i>, librdf_statement* <i>statement</i>)</dt> 
 
<dt>int <b>librdf_storage_contains_statement</b>(librdf_storage* <i>storage</i>, librdf_statement* <i>statement</i>)</dt> 
 
<dt>librdf_stream* <b>librdf_storage_serialise</b>(librdf_storage* <i>storage</i>)</dt> 
 
<dt>librdf_stream* <b>librdf_storage_find_statements</b>(librdf_storage* <i>storage</i>, librdf_statement* <i>statement</i>)</dt> 
 
<dt>librdf_iterator* <b>librdf_storage_get_sources</b>(librdf_storage* <i>storage</i>, librdf_node* <i>arc</i>, librdf_node* <i>target</i>)</dt> 
 
<dt>librdf_iterator* <b>librdf_storage_get_arcs</b>(librdf_storage* <i>storage</i>, librdf_node* <i>source</i>, librdf_node* <i>target</i>)</dt> 
 
<dt>librdf_iterator* <b>librdf_storage_get_targets</b>(librdf_storage* <i>storage</i>, librdf_node* <i>source</i>, librdf_node* <i>arc</i>)</dt> 
 
<dt>librdf_iterator* <b>librdf_storage_get_arcs_in</b>(librdf_storage* <i>storage</i>, librdf_node* <i>node</i>)</dt> 
 
<dt>librdf_iterator* <b>librdf_storage_get_arcs_out</b>(librdf_storage* <i>storage</i>, librdf_node* <i>node</i>)</dt> 
 
<dt>int <b>librdf_storage_has_arc_in</b>(librdf_storage* <i>storage</i>, librdf_node* <i>node</i>, librdf_node* <i>property</i>)</dt> 
 
<dt>int <b>librdf_storage_has_arc_out</b>(librdf_storage* <i>storage</i>, librdf_node* <i>node</i>, librdf_node* <i>property</i>)</dt> 
 
<dt>int <b>librdf_storage_context_add_statement</b>(librdf_storage* <i>storage</i>, librdf_node* <i>context</i>, librdf_statement* <i>statement</i>)</dt> 
 
<dt>int <b>librdf_storage_context_add_statements</b>(librdf_storage* <i>storage</i>, librdf_node* <i>context</i>, librdf_stream* <i>stream</i>)</dt> 
 
<dt>int <b>librdf_storage_context_remove_statement</b>(librdf_storage* <i>storage</i>, librdf_node* <i>context</i>, librdf_statement* <i>statement</i>)</dt> 
 
<dt>int <b>librdf_storage_context_remove_statements</b>(librdf_storage* <i>storage</i>, librdf_node* <i>context</i>)</dt> 
 
<dt>librdf_stream* <b>librdf_storage_context_as_stream</b>(librdf_storage* <i>storage</i>, librdf_node* <i>context</i>)</dt> 
 
<dt>int <b>librdf_storage_supports_query</b>(librdf_storage* <i>storage</i>, librdf_query* <i>query</i>)</dt> 
 
<dt>librdf_stream* <b>librdf_storage_query</b>(librdf_storage* <i>storage</i>, librdf_query* <i>query</i>)</dt> 
 
<dt>void <b>librdf_storage_sync</b>(librdf_storage* <i>storage</i>)</dt> 

</dl> <h3>class parser</h3>
<dl> 
<dt>void <b>librdf_parser_register_factory</b>(librdf_world* <i>world</i>, const char* <i>name</i>, const char* <i>mime_type</i>, const char* <i>uri_string</i>, void (*<i>factory</i>) (librdf_parser_factory*))</dt> 
 
<dt>librdf_parser* <b>librdf_new_parser</b>(librdf_world* <i>world</i>, const char* <i>name</i>, const char* <i>mime_type</i>, librdf_uri* <i>type_uri</i>)</dt> 
 
<dt>librdf_parser* <b>librdf_new_parser_from_factory</b>(librdf_world* <i>world</i>, librdf_parser_factory* <i>factory</i>)</dt> 
 
<dt>void <b>librdf_free_parser</b>(librdf_parser* <i>parser</i>)</dt> 
 
<dt>librdf_stream* <b>librdf_parser_parse_as_stream</b>(librdf_parser* <i>parser</i>, librdf_uri* <i>uri</i>, librdf_uri* <i>base_uri</i>)</dt> 
 
<dt>int <b>librdf_parser_parse_into_model</b>(librdf_parser* <i>parser</i>, librdf_uri* <i>uri</i>, librdf_uri* <i>base_uri</i>, librdf_model* <i>model</i>)</dt> 
 
<dt>librdf_stream* <b>librdf_parser_parse_string_as_stream</b>(librdf_parser* <i>parser</i>, const unsigned char* <i>string</i>, librdf_uri* <i>base_uri</i>)</dt> 
 
<dt>int librdf_parser_parse_string_into_model(librdf_parser* <i>parser</i>, const unsigned char* <i>string</i>, librdf_uri* <i>base_uri</i>, librdf_model* <i>model</i>)</dt> 
 
<dt>void <b>librdf_parser_set_error</b>(librdf_parser* <i>parser</i>, void* <i>user_data</i>, void (*<i>error_fn</i>)(void* <i>user_data</i>, const char* <i>msg</i>, ...))</dt> 
 
<dt>void <b>librdf_parser_set_warning</b>(librdf_parser* <i>parser</i>, void* <i>user_data</i>, void (*<i>warning_fn</i>)(void* <i>user_data</i>, const char* <i>msg</i>, ...))</dt> 
 
<dt>librdf_node* <b>librdf_parser_get_feature</b>(librdf_parser* <i>parser</i>, librdf_uri* <i>feature</i>)</dt> 
 
<dt>int <b>librdf_parser_set_feature</b>(librdf_parser* <i>parser</i>, librdf_uri* <i>feature</i>, librdf_node* <i>value</i>)</dt> 

</dl> <h3>class serializer</h3>
<dl> 
<dt>librdf_serializer* librdf_new_serializer(librdf_world* <i>world</i>, const char *<i>name</i>, const char *<i>mime_type</i>, librdf_uri *<i>type_uri</i>)</dt> 
 
<dt>librdf_serializer* librdf_new_serializer_from_factory(librdf_world* <i>world</i>, librdf_serializer_factory *<i>factory</i>)</dt> 
 
<dt>void librdf_free_serializer(librdf_serializer *<i>serializer</i>)</dt> 
 
<dt>int librdf_serializer_serialize_model(librdf_serializer* <i>serializer</i>, FILE* <i>handle</i>, librdf_uri* <i>base_uri</i>, librdf_model* <i>model</i>)</dt> 
 
<dt>int librdf_serializer_serialize_model_to_file(librdf_serializer* <i>serializer</i>, const char *<i>name</i>, librdf_uri* <i>base_uri</i>, librdf_model* <i>model</i>)</dt> 
 
<dt>void librdf_serializer_set_error(librdf_serializer* <i>serializer</i>, void *<i>user_data</i>, void (*<i>error_fn</i>)(void *user_data, const char *msg, ...))</dt> 
 
<dt>void librdf_serializer_set_warning(librdf_serializer* <i>serializer</i>, void *<i>user_data</i>, void (*<i>warning_fn</i>)(void *user_data, const char *msg, ...))</dt> 
 
<dt>librdf_node* librdf_serializer_get_feature(librdf_serializer* <i>serializer</i>, librdf_uri* <i>feature</i>)</dt> 
 
<dt>int librdf_serializer_set_feature(librdf_serializer* <i>serializer</i>, librdf_uri* <i>feature</i>, librdf_node* <i>value</i>)b</dt> 
 
<dt>int librdf_serializer_set_namespace(librdf_serializer* <i>serializer</i>, librdf_uri* <i>uri</i>, const char* <i>prefix</i>)</dt> 

</dl> <h3>class stream</h3>
<dl> 
<dt>librdf_stream* <b>librdf_new_stream</b>(librdf_world* <i>world</i>, void* <i>context</i>, int (*<i>end_of_stream</i>)(void*), librdf_statement* (*<i>next_statement</i>)(void*), void (*<i>finished</i>)(void*))</dt> 
 
<dt>librdf_stream* <b>librdf_new_stream_from_node_iterator</b>(librdf_iterator* <i>iterator</i>, librdf_statement* <i>statement</i>, librdf_statement_part <i>field</i>)</dt> 
 
<dt>void <b>librdf_free_stream</b>(librdf_stream* <i>stream</i>)</dt> 
 
<dt>int <b>librdf_stream_end</b>(librdf_stream* <i>stream</i>)</dt> 
 
<dt>int <b>librdf_stream_next</b>(librdf_stream* <i>stream</i>)</dt> 
 
<dt>librdf_statement* <b>librdf_stream_get_object</b>(librdf_stream* <i>stream</i>)</dt> 
 
<dt>void* <b>librdf_stream_get_context</b>(librdf_stream* <i>stream</i>)</dt> 
 
<dt>void <b>librdf_stream_set_map</b>(librdf_stream* <i>stream</i>, librdf_statement* (*<i>map</i>)(void* <i>context</i>, librdf_statement* <i>statement</i>), void* <i>map_context</i>)</dt> 
 
<dt>void <b>librdf_stream_print</b>(librdf_stream* <i>stream</i>, FILE* <i>fh</i>)</dt> 

</dl> <h2>EXAMPLES</h2>
<pre>  #include &lt;redland.h&gt;
  librdf_storage *storage;
  librdf_model* model;
  librdf_statement* statement;
  librdf_world* world
  world=librdf_new_world();
  librdf_world_open(world);
  storage=librdf_new_storage(world, &quot;hashes&quot;, &quot;test&quot;, &quot;hash-type='bdb',dir='.'&quot;);
  model=librdf_new_model(world, storage, NULL);
  statement=librdf_new_statement_from_nodes(world, librdf_new_node_from_uri_string(world, &quot;http://purl.org/net/dajobe/&quot;), librdf_new_node_from_uri_string(world, &quot;http://purl.org/dc/elements/1.1/creator&quot;), librdf_new_node_from_literal(world, &quot;Dave Beckett&quot;, NULL, 0));
  librdf_model_add_statement(model, statement);
  librdf_free_statement(statement);
  librdf_model_print(model, stdout);
  librdf_free_model(model);
  librdf_free_storage(storage);
  librdf_free_world(world);
</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/3-libraptor/">libraptor</a></i>(3), <i>libxml</i>(4).</p> <h2>HISTORY</h2>
<p>The <b>redland</b> RDF library was created by Dave Beckett in June 2000.</p> <h2>AUTHOR</h2>
<p>Dave Beckett &lt;http://purl.org/net/dajobe/&gt;,</p>
