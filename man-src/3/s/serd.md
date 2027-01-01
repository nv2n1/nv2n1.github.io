---
title: "serd(3)"
name: "serd"
section: "3"
letter: "s"
url: "/docs/linux/man/3-serd/"
description: "serd – A lightweight RDF syntax library"
---

<p>serd – A lightweight RDF syntax library</p> <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct SerdNode struct SerdChunk struct SerdError struct SerdURI</p><h3>Typedefs</h3><pre><code>typedef struct SerdEnvImpl SerdEnv
typedef struct SerdReaderImpl SerdReader
typedef struct SerdWriterImpl SerdWriter
typedef uint32_t SerdStatementFlags
typedef uint32_t SerdNodeFlags</code></pre><h3>Enumerations</h3><p>enum SerdStatus enum SerdSyntax enum SerdStatementFlag enum SerdType enum SerdNodeFlag enum SerdStyle</p><h3>Functions</h3><pre><code>void serd_free (void *ptr)</code></pre><h3>String Utilities</h3><pre><code>const uint8_t * serd_strerror (SerdStatus status)
size_t serd_strlen (const uint8_t *str, size_t *n_bytes, SerdNodeFlags *flags)
double serd_strtod (const char *str, char **endptr)
void * serd_base64_decode (const uint8_t *str, size_t len, size_t *size)</code></pre><h3>Byte Streams</h3><pre><code>typedef int(* SerdStreamErrorFunc) (void *stream)
typedef size_t(* SerdSource) (void *buf, size_t size, size_t nmemb, void *stream)
typedef size_t(* SerdSink) (const void *buf, size_t len, void *stream)</code></pre><h3>URI</h3><pre><code>static const SerdURI SERD_URI_NULL
const uint8_t * serd_uri_to_path (const uint8_t *uri)
uint8_t * serd_file_uri_parse (const uint8_t *uri, uint8_t **hostname)
bool serd_uri_string_has_scheme (const uint8_t *utf8)
SerdStatus serd_uri_parse (const uint8_t *utf8, SerdURI *out)
void serd_uri_resolve (const SerdURI *r, const SerdURI *base, SerdURI *t)
size_t serd_uri_serialise (const SerdURI *uri, SerdSink sink, void *stream)
size_t serd_uri_serialise_relative (const SerdURI *uri, const SerdURI *base, const SerdURI *root, SerdSink sink, void *stream)</code></pre><h3>Node</h3><pre><code>static const SerdNode SERD_NODE_NULL = { NULL, 0, 0, 0, SERD_NOTHING }
SerdNode serd_node_from_string (SerdType type, const uint8_t *str)
SerdNode serd_node_from_substring (SerdType type, const uint8_t *str, size_t len)
SerdNode serd_node_copy (const SerdNode *node)
bool serd_node_equals (const SerdNode *a, const SerdNode *b)
SerdNode serd_node_new_uri_from_node (const SerdNode *uri_node, const SerdURI *base, SerdURI *out)
SerdNode serd_node_new_uri_from_string (const uint8_t *str, const SerdURI *base, SerdURI *out)
SerdNode serd_node_new_file_uri (const uint8_t *path, const uint8_t *hostname, SerdURI *out, bool escape)
SerdNode serd_node_new_uri (const SerdURI *uri, const SerdURI *base, SerdURI *out)
SerdNode serd_node_new_relative_uri (const SerdURI *uri, const SerdURI *base, const SerdURI *root, SerdURI *out)
SerdNode serd_node_new_decimal (double d, unsigned frac_digits)
SerdNode serd_node_new_integer (int64_t i)
SerdNode serd_node_new_blob (const void *buf, size_t size, bool wrap_lines)
void serd_node_free (SerdNode *node)</code></pre><h3>Event Handlers</h3><pre><code>typedef SerdStatus(* SerdErrorSink) (void *handle, const SerdError *error)
typedef SerdStatus(* SerdBaseSink) (void *handle, const SerdNode *uri)
typedef SerdStatus(* SerdPrefixSink) (void *handle, const SerdNode *name, const SerdNode *uri)
typedef SerdStatus(* SerdStatementSink) (void *handle, SerdStatementFlags flags, const SerdNode *graph, const SerdNode *subject, const SerdNode *predicate, const SerdNode *object, const SerdNode *object_datatype, const SerdNode *object_lang)
typedef SerdStatus(* SerdEndSink) (void *handle, const SerdNode *node)</code></pre><h3>Environment</h3><pre><code>SerdEnv * serd_env_new (const SerdNode *base_uri)
void serd_env_free (SerdEnv *env)
const SerdNode * serd_env_get_base_uri (const SerdEnv *env, SerdURI *out)
SerdStatus serd_env_set_base_uri (SerdEnv *env, const SerdNode *uri)
SerdStatus serd_env_set_prefix (SerdEnv *env, const SerdNode *name, const SerdNode *uri)
SerdStatus serd_env_set_prefix_from_strings (SerdEnv *env, const uint8_t *name, const uint8_t *uri)
bool serd_env_qualify (const SerdEnv *env, const SerdNode *uri, SerdNode *prefix, SerdChunk *suffix)
SerdStatus serd_env_expand (const SerdEnv *env, const SerdNode *curie, SerdChunk *uri_prefix, SerdChunk *uri_suffix)
SerdNode serd_env_expand_node (const SerdEnv *env, const SerdNode *node)
void serd_env_foreach (const SerdEnv *env, SerdPrefixSink func, void *handle)</code></pre><h3>Reader</h3><pre><code>SerdReader * serd_reader_new (SerdSyntax syntax, void *handle, void(*free_handle)(void *), SerdBaseSink base_sink, SerdPrefixSink prefix_sink, SerdStatementSink statement_sink, SerdEndSink end_sink)
void serd_reader_set_strict (SerdReader *reader, bool strict)
void serd_reader_set_error_sink (SerdReader *reader, SerdErrorSink error_sink, void *error_handle)
void * serd_reader_get_handle (const SerdReader *reader)
void serd_reader_add_blank_prefix (SerdReader *reader, const uint8_t *prefix)
void serd_reader_set_default_graph (SerdReader *reader, const SerdNode *graph)
SerdStatus serd_reader_read_file (SerdReader *reader, const uint8_t *uri)
SerdStatus serd_reader_start_stream (SerdReader *reader, FILE *file, const uint8_t *name, bool bulk)
SerdStatus serd_reader_start_source_stream (SerdReader *reader, SerdSource read_func, SerdStreamErrorFunc error_func, void *stream, const uint8_t *name, size_t page_size)
SerdStatus serd_reader_read_chunk (SerdReader *reader)
SerdStatus serd_reader_end_stream (SerdReader *reader)
SerdStatus serd_reader_read_file_handle (SerdReader *reader, FILE *file, const uint8_t *name)
SerdStatus serd_reader_read_source (SerdReader *reader, SerdSource source, SerdStreamErrorFunc error, void *stream, const uint8_t *name, size_t page_size)
SerdStatus serd_reader_read_string (SerdReader *reader, const uint8_t *utf8)
void serd_reader_free (SerdReader *reader)</code></pre><h3>Writer</h3><pre><code>SerdWriter * serd_writer_new (SerdSyntax syntax, SerdStyle style, SerdEnv *env, const SerdURI *base_uri, SerdSink ssink, void *stream)
void serd_writer_free (SerdWriter *writer)
SerdEnv * serd_writer_get_env (SerdWriter *writer)
size_t serd_file_sink (const void *buf, size_t len, void *stream)
size_t serd_chunk_sink (const void *buf, size_t len, void *stream)
uint8_t * serd_chunk_sink_finish (SerdChunk *stream)
void serd_writer_set_error_sink (SerdWriter *writer, SerdErrorSink error_sink, void *error_handle)
void serd_writer_chop_blank_prefix (SerdWriter *writer, const uint8_t *prefix)
SerdStatus serd_writer_set_base_uri (SerdWriter *writer, const SerdNode *uri)
SerdStatus serd_writer_set_root_uri (SerdWriter *writer, const SerdNode *uri)
SerdStatus serd_writer_set_prefix (SerdWriter *writer, const SerdNode *name, const SerdNode *uri)
SerdStatus serd_writer_write_statement (SerdWriter *writer, SerdStatementFlags flags, const SerdNode *graph, const SerdNode *subject, const SerdNode *predicate, const SerdNode *object, const SerdNode *datatype, const SerdNode *lang)
SerdStatus serd_writer_end_anon (SerdWriter *writer, const SerdNode *node)
SerdStatus serd_writer_finish (SerdWriter *writer)</code></pre> <h2>struct SerdNode</h2>
<p>A syntactic RDF node.</p>
<p><b>Data Fields:</b></p>
<p>const uint8_t * <i>buf</i> Value string.
</p><p>size_t <i>n_bytes</i> Size in bytes (not including null) <br/>
</p>
<p>size_t <i>n_chars</i> Length in characters (not including null) <br/>
</p>
<p><b>SerdNodeFlags</b> <i>flags</i> Node flags (e.g. string properties) <br/>
</p>
<p><b>SerdType</b> <i>type</i> Node type. <br/>
</p> <h2>struct SerdChunk</h2>
<p>An unterminated string fragment.</p>
<p><b>Data Fields:</b></p>
<p>const uint8_t * <i>buf</i> Start of chunk.
</p><p>size_t <i>len</i> Length of chunk in bytes. <br/>
</p> <h2>struct SerdError</h2>
<p>An error description.</p>
<p><b>Data Fields:</b></p>
<p><b>SerdStatus</b> <i>status</i> Error code.
</p><p>const uint8_t * <i>filename</i> File where error was encountered, or NULL. <br/>
</p>
<p>unsigned <i>line</i> Line where error was encountered, or 0. <br/>
</p>
<p>unsigned <i>col</i> Column where error was encountered. <br/>
</p>
<p>const char * <i>fmt</i> Message format string (printf style) <br/>
</p>
<p>va_list * <i>args</i> Arguments for fmt. <br/>
</p> <h2>struct SerdURI</h2>
<p>A parsed URI.</p>
<p>This struct directly refers to chunks in other strings, it does not own any memory itself. Thus, URIs can be parsed and/or resolved against a base URI in-place without allocating memory.</p>
<p><b>Data Fields:</b></p>
<p><b>SerdChunk</b> <i>scheme</i> Scheme.
</p><p><b>SerdChunk</b> <i>authority</i> Authority. <br/>
</p>
<p><b>SerdChunk</b> <i>path_base</i> Path prefix if relative. <br/>
</p>
<p><b>SerdChunk</b> <i>path</i> Path suffix. <br/>
</p>
<p><b>SerdChunk</b> <i>query</i> Query. <br/>
</p>
<p><b>SerdChunk</b> <i>fragment</i> Fragment. <br/>
</p> <h2>Typedef Documentation</h2> <h3>typedef struct SerdEnvImpl <b>SerdEnv</b></h3>
<p>Environment. Represents the state required to resolve a CURIE or relative URI, e.g. the base URI and set of namespace prefixes at a particular point.</p> <h3>typedef struct SerdReaderImpl <b>SerdReader</b></h3>
<p>RDF reader. Parses RDF by calling user-provided sink functions as input is consumed (much like an XML SAX parser).</p> <h3>typedef struct SerdWriterImpl <b>SerdWriter</b></h3>
<p>RDF writer. Provides a number of functions to allow writing RDF syntax out to some stream. These functions are deliberately compatible with the sink functions used by SerdReader, so a reader can be directly connected to a writer to re-serialise a document with minimal overhead.</p> <h3>typedef uint32_t <b>SerdStatementFlags</b></h3>
<p>Bitwise OR of SerdStatementFlag values.</p> <h3>typedef uint32_t <b>SerdNodeFlags</b></h3>
<p>Bitwise OR of SerdNodeFlag values.</p> <h3>typedef int(* SerdStreamErrorFunc) (void *stream)</h3>
<p>Function to detect I/O stream errors. Identical semantics to ferror<b>.</b></p>
<p><b>Returns</b></p>
<p>Non-zero if stream<b> has encountered an error.</b></p> <h3>typedef size_t(* SerdSource) (void *buf, size_t size, size_t nmemb, void *stream)</h3>
<p>Source function for raw string input. Identical semantics to fread<b>, but may set errno for more informative error reporting than supported by SerdStreamErrorFunc.</b></p>
<p><b>Parameters</b></p>
<p><i>buf</i> Output buffer.
<br/>
<i>size</i> Size of a single element of data in bytes (always 1).
<br/>
<i>nmemb</i> Number of elements to read.
<br/>
<i>stream</i> Stream to read from (FILE* for fread).</p>
<p><b>Returns</b></p>
<p>Number of elements (bytes) read.</p> <h3>typedef size_t(* SerdSink) (const void *buf, size_t len, void *stream)</h3>
<p>Sink function for raw string output.</p> <h3>typedef <b>SerdStatus</b>(* SerdErrorSink) (void *handle, const <b>SerdError</b> *error)</h3>
<p>Sink (callback) for errors.</p>
<p><b>Parameters</b></p>
<p><i>handle</i> Handle for user data.
<br/>
<i>error</i> Error description.</p> <h3>typedef <b>SerdStatus</b>(* SerdBaseSink) (void *handle, const <b>SerdNode</b> *uri)</h3>
<p>Sink (callback) for base URI changes. Called whenever the base URI of the serialisation changes.</p> <h3>typedef <b>SerdStatus</b>(* SerdPrefixSink) (void *handle, const <b>SerdNode</b> *name, const <b>SerdNode</b> *uri)</h3>
<p>Sink (callback) for namespace definitions. Called whenever a prefix is defined in the serialisation.</p> <h3>typedef <b>SerdStatus</b>(* SerdStatementSink) (void *handle, <b>SerdStatementFlags</b> flags, const <b>SerdNode</b> *graph, const <b>SerdNode</b> *subject, const <b>SerdNode</b> *predicate, const <b>SerdNode</b> *object, const <b>SerdNode</b> *object_datatype, const <b>SerdNode</b> *object_lang)</h3>
<p>Sink (callback) for statements. Called for every RDF statement in the serialisation.</p> <h3>typedef <b>SerdStatus</b>(* SerdEndSink) (void *handle, const <b>SerdNode</b> *node)</h3>
<p>Sink (callback) for anonymous node end markers. This is called to indicate that the anonymous node with the given value<b> will no longer be referred to by any future statements (i.e. the anonymous serialisation of the node is finished).</b></p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>SerdStatus</b></h3>
<p>Return status code.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b></b><i>SERD_SUCCESS </i><b></b><i></i></dt> 
<dd>No error.</dd> 
<dt><b></b><i>SERD_FAILURE </i><b></b><i></i></dt> 
<dd>Non-fatal failure.</dd> 
<dt><b></b><i>SERD_ERR_UNKNOWN </i><b></b><i></i></dt> 
<dd>Unknown error.</dd> 
<dt><b></b><i>SERD_ERR_BAD_SYNTAX </i><b></b><i></i></dt> 
<dd>Invalid syntax.</dd> 
<dt><b></b><i>SERD_ERR_BAD_ARG </i><b></b><i></i></dt> 
<dd>Invalid argument.</dd> 
<dt><b></b><i>SERD_ERR_NOT_FOUND </i><b></b><i></i></dt> 
<dd>Not found.</dd> 
<dt><b></b><i>SERD_ERR_ID_CLASH </i><b></b><i></i></dt> 
<dd>Encountered clashing blank node IDs.</dd> 
<dt><b></b><i>SERD_ERR_BAD_CURIE </i><b></b><i></i></dt> 
<dd>Invalid CURIE (e.g. prefix does not exist)</dd> 
<dt><b></b><i>SERD_ERR_INTERNAL </i><b></b><i></i></dt> 
<dd>Unexpected internal error (should not happen)</dd>
</dl> <h3>enum <b>SerdSyntax</b></h3>
<p>RDF syntax type.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b></b><i>SERD_TURTLE </i><b></b><i></i></dt> 
<dd>Turtle - Terse RDF Triple Language (UTF-8).</dd>
</dl>
<p><b>See also</b></p>
<p>Turtle<b></b></p>
<dl> 
<dt><b></b><i>SERD_NTRIPLES </i><b></b><i></i></dt> 
<dd>NTriples - Line-based RDF triples (ASCII).</dd>
</dl>
<p><b>See also</b></p>
<p>NTriples<b></b></p>
<dl> 
<dt><b></b><i>SERD_NQUADS </i><b></b><i></i></dt> 
<dd>NQuads - Line-based RDF quads (UTF-8).</dd>
</dl>
<p><b>See also</b></p>
<p>NQuads<b></b></p>
<dl> 
<dt><b></b><i>SERD_TRIG </i><b></b><i></i></dt> 
<dd>TriG - Terse RDF quads (UTF-8).</dd>
</dl>
<p><b>See also</b></p>
<p>Trig<b></b></p> <h3>enum <b>SerdStatementFlag</b></h3>
<p>Flags indicating inline abbreviation information for a statement.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b></b><i>SERD_EMPTY_S </i><b></b><i></i></dt> 
<dd>Empty blank node subject.</dd> 
<dt><b></b><i>SERD_EMPTY_O </i><b></b><i></i></dt> 
<dd>Empty blank node object.</dd> 
<dt><b></b><i>SERD_ANON_S_BEGIN </i><b></b><i></i></dt> 
<dd>Start of anonymous subject.</dd> 
<dt><b></b><i>SERD_ANON_O_BEGIN </i><b></b><i></i></dt> 
<dd>Start of anonymous object.</dd> 
<dt><b></b><i>SERD_ANON_CONT </i><b></b><i></i></dt> 
<dd>Continuation of anonymous node.</dd> 
<dt><b></b><i>SERD_LIST_S_BEGIN </i><b></b><i></i></dt> 
<dd>Start of list subject.</dd> 
<dt><b></b><i>SERD_LIST_O_BEGIN </i><b></b><i></i></dt> 
<dd>Start of list object.</dd> 
<dt><b></b><i>SERD_LIST_CONT </i><b></b><i></i></dt> 
<dd>Continuation of list.</dd>
</dl> <h3>enum <b>SerdType</b></h3>
<p>Type of a syntactic RDF node. This is more precise than the type of an abstract RDF node. An abstract node is either a resource, literal, or blank. In syntax there are two ways to refer to a resource (by URI or CURIE) and two ways to refer to a blank (by ID or anonymously). Anonymous (inline) blank nodes are expressed using SerdStatementFlags rather than this type.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b></b><i>SERD_NOTHING </i><b></b><i></i></dt> 
<dd>The type of a nonexistent node. This type is useful as a sentinel, but is never emitted by the reader.</dd> 
<dt><b></b><i>SERD_LITERAL </i><b></b><i></i></dt> 
<dd>Literal value. A literal optionally has either a language, or a datatype (not both).</dd> 
<dt><b></b><i>SERD_URI </i><b></b><i></i></dt> 
<dd>URI (absolute or relative). Value is an unquoted URI string, which is either a relative reference with respect to the current base URI (e.g. 'foo/bar'), or an absolute URI (e.g. 'http://example.org/foo').</dd>
</dl>
<p><b>See also</b></p>
<p>RFC3986<b>.</b></p>
<dl> 
<dt><b></b><i>SERD_CURIE </i><b></b><i></i></dt> 
<dd>CURIE, a shortened URI. Value is an unquoted CURIE string relative to the current environment, e.g. 'rdf:type'.</dd>
</dl>
<p><b>See also</b></p>
<p>CURIE Syntax 1.0<b></b></p>
<dl> 
<dt><b></b><i>SERD_BLANK </i><b></b><i></i></dt> 
<dd>A blank node. Value is a blank node ID, e.g. 'id3', which is meaningful only within this serialisation.</dd>
</dl>
<p><b>See also</b></p>
<p>Turtle nodeID<b></b></p> <h3>enum <b>SerdNodeFlag</b></h3>
<p>Flags indicating certain string properties relevant to serialisation.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b></b><i>SERD_HAS_NEWLINE </i><b></b><i></i></dt> 
<dd>Contains line breaks ('\n' or '\r')</dd> 
<dt><b></b><i>SERD_HAS_QUOTE </i><b></b><i></i></dt> 
<dd>Contains quotes (''')</dd>
</dl> <h3>enum <b>SerdStyle</b></h3>
<p>Syntax style options. The style of the writer output can be controlled by ORing together values from this enumeration. Note that some options are only supported for some syntaxes (e.g. NTriples does not support abbreviation and is always ASCII).</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b></b><i>SERD_STYLE_ABBREVIATED </i><b></b><i></i></dt> 
<dd>Abbreviate triples when possible.</dd> 
<dt><b></b><i>SERD_STYLE_ASCII </i><b></b><i></i></dt> 
<dd>Escape all non-ASCII characters.</dd> 
<dt><b></b><i>SERD_STYLE_RESOLVED </i><b></b><i></i></dt> 
<dd>Resolve URIs against base URI.</dd> 
<dt><b></b><i>SERD_STYLE_CURIED </i><b></b><i></i></dt> 
<dd>Shorten URIs into CURIEs.</dd> 
<dt><b></b><i>SERD_STYLE_BULK </i><b></b><i></i></dt> 
<dd>Write output in pages.</dd>
</dl> <h2>Function Documentation</h2> <h3>void serd_free (void * ptr)</h3>
<p>Free memory allocated by Serd. This function exists because some systems require memory allocated by a library to be freed by code in the same library. It is otherwise equivalent to the standard C free() function.</p> <h3>const uint8_t* serd_strerror (<b>SerdStatus</b> status)</h3>
<p>Return a string describing a status code.</p> <h3>size_t serd_strlen (const uint8_t * str, size_t * n_bytes, <b>SerdNodeFlags</b> * flags)</h3>
<p>Measure a UTF-8 string.</p>
<p><b>Returns</b></p>
<p>Length of str<b> in characters (except NULL).</b></p>
<p><b>Parameters</b></p>
<p><i>str</i> A null-terminated UTF-8 string.
<br/>
<i>n_bytes</i> (Output) Set to the size of str<i> in bytes (except NULL).</i>
<br/>
<i>flags</i> (Output) Set to the applicable flags.</p> <h3>double serd_strtod (const char * str, char ** endptr)</h3>
<p>Parse a string to a double. The API of this function is identical to the standard C strtod function, except this function is locale-independent and always matches the lexical format used in the Turtle grammar (the decimal point is always '.').</p> <h3>void* serd_base64_decode (const uint8_t * str, size_t len, size_t * size)</h3>
<p>Decode a base64 string. This function can be used to deserialise a blob node created with <b>serd_node_new_blob()</b>.</p>
<p><b>Parameters</b></p>
<p><i>str</i> Base64 string to decode.
<br/>
<i>len</i> The length of str<i>.</i>
<br/>
<i>size</i> Set to the size of the returned blob in bytes.</p>
<p><b>Returns</b></p>
<p>A newly allocated blob which must be freed with <b>serd_free()</b>.</p> <h3>const uint8_t* serd_uri_to_path (const uint8_t * uri)</h3>
<p>Return the local path for uri<b>, or NULL if uri</b> is not a file URI. Note this (inappropriately named) function only removes the file scheme if necessary, and returns uri<b> unmodified if it is an absolute path. Percent encoding and other issues are not handled, to properly convert a file URI to a path, use </b><b>serd_file_uri_parse()</b><b>.</b></p> <h3>uint8_t* serd_file_uri_parse (const uint8_t * uri, uint8_t ** hostname)</h3>
<p>Get the unescaped path and hostname from a file URI.</p>
<p><b>Parameters</b></p>
<p><i>uri</i> A file URI.
<br/>
<i>hostname</i> If non-NULL, set to the hostname, if present.</p>
<p><b>Returns</b></p>
<p>The path component of the URI.</p>
<p>The returned path and *hostname<b> must be freed with </b><b>serd_free()</b><b>.</b></p> <h3>bool serd_uri_string_has_scheme (const uint8_t * utf8)</h3>
<p>Return true iff utf8<b> starts with a valid URI scheme.</b></p> <h3><b>SerdStatus</b> serd_uri_parse (const uint8_t * utf8, <b>SerdURI</b> * out)</h3>
<p>Parse utf8<b>, writing result to out</b>.</p> <h3>void serd_uri_resolve (const <b>SerdURI</b> * r, const <b>SerdURI</b> * base, <b>SerdURI</b> * t)</h3>
<p>Set target t<b> to reference r</b> resolved against base<b>.</b></p>
<p><b>See also</b></p>
<p>http://tools.ietf.org/html/rfc3986#section-5.2.2</p> <h3>size_t serd_uri_serialise (const <b>SerdURI</b> * uri, <b>SerdSink</b> sink, void * stream)</h3>
<p>Serialise uri<b> with a series of calls to sink</b>.</p> <h3>size_t serd_uri_serialise_relative (const <b>SerdURI</b> * uri, const <b>SerdURI</b> * base, const <b>SerdURI</b> * root, <b>SerdSink</b> sink, void * stream)</h3>
<p>Serialise uri<b> relative to base</b> with a series of calls to sink<b>. The uri</b> is written as a relative URI iff if it a child of base<b> and root</b>. The optional root<b> parameter must be a prefix of base</b> and can be used keep up-references ('../') within a certain namespace.</p> <h3><b>SerdNode</b> serd_node_from_string (<b>SerdType</b> type, const uint8_t * str)</h3>
<p>Make a (shallow) node from str<b>. This measures, but does not copy, str</b>. No memory is allocated.</p> <h3><b>SerdNode</b> serd_node_from_substring (<b>SerdType</b> type, const uint8_t * str, size_t len)</h3>
<p>Make a (shallow) node from a prefix of str<b>. This measures, but does not copy, str</b>. No memory is allocated. Note that the returned node may not be null terminated.</p> <h3><b>SerdNode</b> serd_node_copy (const <b>SerdNode</b> * node)</h3>
<p>Make a deep copy of node<b>.</b></p>
<p><b>Returns</b></p>
<p>a node that the caller must free with <b>serd_node_free()</b>.</p> <h3>bool serd_node_equals (const <b>SerdNode</b> * a, const <b>SerdNode</b> * b)</h3>
<p>Return true iff a<b> is equal to b</b>.</p> <h3><b>SerdNode</b> serd_node_new_uri_from_node (const <b>SerdNode</b> * uri_node, const <b>SerdURI</b> * base, <b>SerdURI</b> * out)</h3>
<p>Simple wrapper for <b>serd_node_new_uri()</b> to resolve a URI node.</p> <h3><b>SerdNode</b> serd_node_new_uri_from_string (const uint8_t * str, const <b>SerdURI</b> * base, <b>SerdURI</b> * out)</h3>
<p>Simple wrapper for <b>serd_node_new_uri()</b> to resolve a URI string.</p> <h3><b>SerdNode</b> serd_node_new_file_uri (const uint8_t * path, const uint8_t * hostname, <b>SerdURI</b> * out, bool escape)</h3>
<p>Create a new file URI node from a file system path and optional hostname. Backslashes in Windows paths will be converted and '' will always be percent encoded. If escape<b> is true, all other invalid characters will be percent encoded as well.</b></p>
<p>If path<b> is relative, hostname</b> is ignored. If out<b> is not NULL, it will be set to the parsed URI.</b></p> <h3><b>SerdNode</b> serd_node_new_uri (const <b>SerdURI</b> * uri, const <b>SerdURI</b> * base, <b>SerdURI</b> * out)</h3>
<p>Create a new node by serialising uri<b> into a new string.</b></p>
<p><b>Parameters</b></p>
<p><i>uri</i> The URI to serialise.
<br/>
<i>base</i> Base URI to resolve uri<i> against (or NULL for no resolution).</i>
<br/>
<i>out</i> Set to the parsing of the new URI (i.e. points only to memory owned by the new returned node).</p> <h3><b>SerdNode</b> serd_node_new_relative_uri (const <b>SerdURI</b> * uri, const <b>SerdURI</b> * base, const <b>SerdURI</b> * root, <b>SerdURI</b> * out)</h3>
<p>Create a new node by serialising uri<b> into a new relative URI.</b></p>
<p><b>Parameters</b></p>
<p><i>uri</i> The URI to serialise.
<br/>
<i>base</i> Base URI to make uri<i> relative to, if possible.</i>
<br/>
<i>root</i> Root URI for resolution (see <b>serd_uri_serialise_relative()</b>).
<br/>
<i>out</i> Set to the parsing of the new URI (i.e. points only to memory owned by the new returned node).</p> <h3><b>SerdNode</b> serd_node_new_decimal (double d, unsigned frac_digits)</h3>
<p>Create a new node by serialising d<b> into an xsd:decimal string. The resulting node will always contain a `.', start with a digit, and end with a digit (i.e. will have a leading and/or trailing `0' if necessary). It will never be in scientific notation. A maximum of frac_digits</b> digits will be written after the decimal point, but trailing zeros will automatically be omitted (except one if d<b> is a round integer).</b></p>
<p>Note that about 16 and 8 fractional digits are required to precisely represent a double and float, respectively.</p>
<p><b>Parameters</b></p>
<p><i>d</i> The value for the new node.
<br/>
<i>frac_digits</i> The maximum number of digits after the decimal place.</p> <h3><b>SerdNode</b> serd_node_new_integer (int64_t i)</h3>
<p>Create a new node by serialising i<b> into an xsd:integer string.</b></p> <h3><b>SerdNode</b> serd_node_new_blob (const void * buf, size_t size, bool wrap_lines)</h3>
<p>Create a node by serialising buf<b> into an xsd:base64Binary string. This function can be used to make a serialisable node out of arbitrary binary data, which can be decoded using </b><b>serd_base64_decode()</b><b>.</b></p>
<p><b>Parameters</b></p>
<p><i>buf</i> Raw binary input data.
<br/>
<i>size</i> Size of buf<i>.</i>
<br/>
<i>wrap_lines</i> Wrap lines at 76 characters to conform to RFC 2045.</p> <h3>void serd_node_free (<b>SerdNode</b> * node)</h3>
<p>Free any data owned by node<b>. Note that if node</b> is itself dynamically allocated (which is not the case for nodes created internally by serd), it will not be freed.</p> <h3><b>SerdEnv</b>* serd_env_new (const <b>SerdNode</b> * base_uri)</h3>
<p>Create a new environment.</p> <h3>void serd_env_free (<b>SerdEnv</b> * env)</h3>
<p>Free ns<b>.</b></p> <h3>const <b>SerdNode</b>* serd_env_get_base_uri (const <b>SerdEnv</b> * env, <b>SerdURI</b> * out)</h3>
<p>Get the current base URI.</p> <h3><b>SerdStatus</b> serd_env_set_base_uri (<b>SerdEnv</b> * env, const <b>SerdNode</b> * uri)</h3>
<p>Set the current base URI.</p> <h3><b>SerdStatus</b> serd_env_set_prefix (<b>SerdEnv</b> * env, const <b>SerdNode</b> * name, const <b>SerdNode</b> * uri)</h3>
<p>Set a namespace prefix.</p> <h3><b>SerdStatus</b> serd_env_set_prefix_from_strings (<b>SerdEnv</b> * env, const uint8_t * name, const uint8_t * uri)</h3>
<p>Set a namespace prefix.</p> <h3>bool serd_env_qualify (const <b>SerdEnv</b> * env, const <b>SerdNode</b> * uri, <b>SerdNode</b> * prefix, <b>SerdChunk</b> * suffix)</h3>
<p>Qualify uri<b> into a CURIE if possible.</b></p> <h3><b>SerdStatus</b> serd_env_expand (const <b>SerdEnv</b> * env, const <b>SerdNode</b> * curie, <b>SerdChunk</b> * uri_prefix, <b>SerdChunk</b> * uri_suffix)</h3>
<p>Expand curie<b>. Errors: SERD_ERR_BAD_ARG if curie</b> is not valid, or SERD_ERR_BAD_CURIE if prefix is not defined in env<b>.</b></p> <h3><b>SerdNode</b> serd_env_expand_node (const <b>SerdEnv</b> * env, const <b>SerdNode</b> * node)</h3>
<p>Expand node<b>, which must be a CURIE or URI, to a full URI. Returns null if node</b> can not be expanded.</p> <h3>void serd_env_foreach (const <b>SerdEnv</b> * env, <b>SerdPrefixSink</b> func, void * handle)</h3>
<p>Call func<b> for each prefix defined in env</b>.</p> <h3><b>SerdReader</b>* serd_reader_new (<b>SerdSyntax</b> syntax, void * handle, void(*)(void *) free_handle, <b>SerdBaseSink</b> base_sink, <b>SerdPrefixSink</b> prefix_sink, <b>SerdStatementSink</b> statement_sink, <b>SerdEndSink</b> end_sink)</h3>
<p>Create a new RDF reader.</p> <h3>void serd_reader_set_strict (<b>SerdReader</b> * reader, bool strict)</h3>
<p>Enable or disable strict parsing. The reader is non-strict (lax) by default, which will tolerate URIs with invalid characters. Setting strict will fail when parsing such files. An error is printed for invalid input in either case.</p> <h3>void serd_reader_set_error_sink (<b>SerdReader</b> * reader, <b>SerdErrorSink</b> error_sink, void * error_handle)</h3>
<p>Set a function to be called when errors occur during reading. The error_sink<b> will be called with handle</b> as its first argument. If no error function is set, errors are printed to stderr in GCC style.</p> <h3>void* serd_reader_get_handle (const <b>SerdReader</b> * reader)</h3>
<p>Return the handle<b> passed to </b><b>serd_reader_new()</b><b>.</b></p> <h3>void serd_reader_add_blank_prefix (<b>SerdReader</b> * reader, const uint8_t * prefix)</h3>
<p>Set a prefix to be added to all blank node identifiers. This is useful when multiple files are to be parsed into the same output (e.g. a store, or other files). Since Serd preserves blank node IDs, this could cause conflicts where two non-equivalent blank nodes are merged, resulting in corrupt data. By setting a unique blank node prefix for each parsed file, this can be avoided, while preserving blank node names.</p> <h3>void serd_reader_set_default_graph (<b>SerdReader</b> * reader, const <b>SerdNode</b> * graph)</h3>
<p>Set the URI of the default graph. If this is set, the reader will emit quads with the graph set to the given node for any statements that are not in a named graph (which is currently all of them since Serd currently does not support any graph syntaxes).</p> <h3><b>SerdStatus</b> serd_reader_read_file (<b>SerdReader</b> * reader, const uint8_t * uri)</h3>
<p>Read a file at a given uri<b>.</b></p> <h3><b>SerdStatus</b> serd_reader_start_stream (<b>SerdReader</b> * reader, FILE * file, const uint8_t * name, bool bulk)</h3>
<p>Start an incremental read from a file handle. Iff bulk<b> is true, file</b> will be read a page at a time. This is more efficient, but uses a page of memory and means that an entire page of input must be ready before any callbacks will fire. To react as soon as input arrives, set bulk<b> to false.</b></p> <h3><b>SerdStatus</b> serd_reader_start_source_stream (<b>SerdReader</b> * reader, <b>SerdSource</b> read_func, <b>SerdStreamErrorFunc</b> error_func, void * stream, const uint8_t * name, size_t page_size)</h3>
<p>Start an incremental read from a user-specified source. The read_func<b> is guaranteed to only be called for page_size</b> elements with size 1 (i.e. page_size<b> bytes).</b></p> <h3><b>SerdStatus</b> serd_reader_read_chunk (<b>SerdReader</b> * reader)</h3>
<p>Read a single 'chunk' of data during an incremental read. This function will read a single top level description, and return. This may be a directive, statement, or several statements; essentially it reads until a '.' is encountered. This is particularly useful for reading directly from a pipe or socket.</p> <h3><b>SerdStatus</b> serd_reader_end_stream (<b>SerdReader</b> * reader)</h3>
<p>Finish an incremental read from a file handle.</p> <h3><b>SerdStatus</b> serd_reader_read_file_handle (<b>SerdReader</b> * reader, FILE * file, const uint8_t * name)</h3>
<p>Read file<b>.</b></p> <h3><b>SerdStatus</b> serd_reader_read_source (<b>SerdReader</b> * reader, <b>SerdSource</b> source, <b>SerdStreamErrorFunc</b> error, void * stream, const uint8_t * name, size_t page_size)</h3>
<p>Read a user-specified byte source.</p> <h3><b>SerdStatus</b> serd_reader_read_string (<b>SerdReader</b> * reader, const uint8_t * utf8)</h3>
<p>Read utf8<b>.</b></p> <h3>void serd_reader_free (<b>SerdReader</b> * reader)</h3>
<p>Free reader<b>.</b></p> <h3><b>SerdWriter</b>* serd_writer_new (<b>SerdSyntax</b> syntax, <b>SerdStyle</b> style, <b>SerdEnv</b> * env, const <b>SerdURI</b> * base_uri, <b>SerdSink</b> ssink, void * stream)</h3>
<p>Create a new RDF writer.</p> <h3>void serd_writer_free (<b>SerdWriter</b> * writer)</h3>
<p>Free writer<b>.</b></p> <h3><b>SerdEnv</b>* serd_writer_get_env (<b>SerdWriter</b> * writer)</h3>
<p>Return the env used by writer<b>.</b></p> <h3>size_t serd_file_sink (const void * buf, size_t len, void * stream)</h3>
<p>A convenience sink function for writing to a FILE*. This function can be used as a SerdSink when writing to a FILE*. The stream<b> parameter must be a FILE* opened for writing.</b></p> <h3>size_t serd_chunk_sink (const void * buf, size_t len, void * stream)</h3>
<p>A convenience sink function for writing to a string. This function can be used as a SerdSink to write to a <b>SerdChunk</b> which is resized as necessary with realloc(). The stream<b> parameter must point to an initialized </b><b>SerdChunk</b><b>. When the write is finished, the string should be retrieved with </b><b>serd_chunk_sink_finish()</b><b>.</b></p> <h3>uint8_t* serd_chunk_sink_finish (<b>SerdChunk</b> * stream)</h3>
<p>Finish a serialisation to a chunk with <b>serd_chunk_sink()</b>. The returned string is the result of the serialisation, which is NULL terminated (by this function) and owned by the caller.</p> <h3>void serd_writer_set_error_sink (<b>SerdWriter</b> * writer, <b>SerdErrorSink</b> error_sink, void * error_handle)</h3>
<p>Set a function to be called when errors occur during writing. The error_sink<b> will be called with handle</b> as its first argument. If no error function is set, errors are printed to stderr.</p> <h3>void serd_writer_chop_blank_prefix (<b>SerdWriter</b> * writer, const uint8_t * prefix)</h3>
<p>Set a prefix to be removed from matching blank node identifiers.</p> <h3><b>SerdStatus</b> serd_writer_set_base_uri (<b>SerdWriter</b> * writer, const <b>SerdNode</b> * uri)</h3>
<p>Set the current output base URI (and emit directive if applicable). Note this function can be safely casted to SerdBaseSink.</p> <h3><b>SerdStatus</b> serd_writer_set_root_uri (<b>SerdWriter</b> * writer, const <b>SerdNode</b> * uri)</h3>
<p>Set the current root URI. The root URI should be a prefix of the base URI. The path of the root URI is the highest path any relative up-reference can refer to. For example, with root file:///foo/root and base file:///foo/root/base, file:///foo/root will be written as &lt;../&gt;, but file:///foo will be written non-relatively as file:///foo. If the root is not explicitly set, it defaults to the base URI, so no up-references will be created at all.</p> <h3><b>SerdStatus</b> serd_writer_set_prefix (<b>SerdWriter</b> * writer, const <b>SerdNode</b> * name, const <b>SerdNode</b> * uri)</h3>
<p>Set a namespace prefix (and emit directive if applicable). Note this function can be safely casted to SerdPrefixSink.</p> <h3><b>SerdStatus</b> serd_writer_write_statement (<b>SerdWriter</b> * writer, <b>SerdStatementFlags</b> flags, const <b>SerdNode</b> * graph, const <b>SerdNode</b> * subject, const <b>SerdNode</b> * predicate, const <b>SerdNode</b> * object, const <b>SerdNode</b> * datatype, const <b>SerdNode</b> * lang)</h3>
<p>Write a statement. Note this function can be safely casted to SerdStatementSink.</p> <h3><b>SerdStatus</b> serd_writer_end_anon (<b>SerdWriter</b> * writer, const <b>SerdNode</b> * node)</h3>
<p>Mark the end of an anonymous node's description. Note this function can be safely casted to SerdEndSink.</p> <h3><b>SerdStatus</b> serd_writer_finish (<b>SerdWriter</b> * writer)</h3>
<p>Finish a write.</p> <h2>Variable Documentation</h2> <h3>const <b>SerdURI</b> SERD_URI_NULL [static]<b></b></h3>
<p><b>Initial value:</b></p>

<pre>= {
    {NULL, 0}, {NULL, 0}, {NULL, 0}, {NULL, 0}, {NULL, 0}, {NULL, 0}
}</pre> <h3>const <b>SerdNode</b> SERD_NODE_NULL = { NULL, 0, 0, 0, <b>SERD_NOTHING</b> } [static]<b></b></h3> <h2>Author</h2>
<p>Generated by Doxygen for Serd from the source code and modified by Dennis Braun &lt;d_braun@kabelmail.de&gt;.</p>
