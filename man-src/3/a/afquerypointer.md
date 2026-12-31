---
title: "afquerypointer(3)"
name: "afquerypointer"
section: "3"
letter: "a"
url: "/docs/linux/man/3-afquerypointer/"
description: "afQuery, afQueryLong, afQueryDouble, afQueryPointer – query the capabilities of the Audio File Library"
---

<p>afQuery, afQueryLong, afQueryDouble, afQueryPointer – query the capabilities of the Audio File Library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;audiofile.h&gt;
AUpvlist afQuery (int querytype, int arg1, int arg2, int arg3, int arg4);
long afQueryLong (int querytype, int arg1, int arg2, int arg3, int arg4);
double afQueryDouble (int querytype, int arg1, int arg2, int arg3,
    int arg4);
void *afQueryPointer (int querytype, int arg1, int arg2, int arg3,
    int arg4);</code></pre><h2>PARAMETERS</h2>
<p><i>querytype</i> can be one of the following:</p>

<p>• AF_QUERYTYPE_FILEFMT</p>

<p>• AF_QUERYTYPE_INST</p>

<p>• AF_QUERYTYPE_INSTPARAM</p>

<p>• AF_QUERYTYPE_COMPRESSION</p>

<p>• AF_QUERYTYPE_COMPRESSIONPARAM</p>

<p>• AF_QUERYTYPE_MISC</p>

<p>• AF_QUERYTYPE_MARK</p>

<p>• AF_QUERYTYPE_LOOP</p>
<p><i>arg1</i>, <i>arg2</i>, <i>arg3</i>, and <i>arg4</i> are integer selectors whose meaning depends upon <i>querytype</i>.</p> <h2>RETURN VALUE</h2>
<p>Upon success, afQuery will return a non-null AUpvlist value. Upon failure, afQuery will return null while afQueryLong and afQueryDouble will return -1 and afQueryPointer will return null.</p>
<p>Pointers representing character strings are owned by the Audio File Library and must not be freed; all other pointer values must be freed by the caller.</p> <h2>DESCRIPTION</h2>
<p>For AF_QUERYTYPE_FILEFMT, the following selectors are valid values for <i>arg1</i>:</p>
<p>AF_QUERY_LABEL</p>
<p>Request a short label string for the format (e.g., &quot;aiff&quot;).</p>
<p>AF_QUERY_NAME</p>
<p>Request a short name for the format (e.g., &quot;MS RIFF WAVE&quot;).</p>
<p>AF_QUERY_DESC</p>
<p>Request a descriptive name for the format (e.g., &quot;Audio Interchange File Format&quot;).</p>
<p>AF_QUERY_IMPLEMENTED</p>
<p>Request a boolean value indicating whether the format is implemented for reading and writing in the Audio File Library.</p>
<p>AF_QUERY_ID_COUNT</p>
<p>Request the total number of formats implemented.</p>
<p>AF_QUERY_IDS</p>
<p>Request an integer array of the id token values of all implemented file formats.</p>
<p>AF_QUERY_COMPRESSION_TYPES</p>
<p>Used with the selector AF_QUERY_VALUE_COUNT in <i>arg2</i>, this will return a long integer containing the number of compression schemes available for use within the format specified in <i>arg3</i>. Used with selector AF_QUERY_VALUES, it returns a pointer to an integer array containing the compression id values of the compression schemes supported by the format specified in <i>arg3</i>.</p>
<p>AF_QUERY_SAMPLE_FORMATS</p>
<p>Used with the selector AF_QUERY_DEFAULT in <i>arg2</i>, this will return the default sample format for the file format specified in <i>arg3</i>.</p>
<p>AF_QUERY_SAMPLE_SIZES</p>
<p>Used with selector AF_QUERY_DEFAULT in <i>arg2</i>, this will return the default sample width for the file format specified in <i>arg3</i>.</p>
<p>For AF_QUERYTYPE_INST, the following selectors are valid for <i>arg1</i>:</p>
<p>AF_QUERY_SUPPORTED</p>
<p>Request a boolean value indicating whether the file format in <i>arg2</i> supports instruments.</p>
<p>AF_QUERY_MAX_NUMBER</p>
<p>Request an integer value indicating the maximum number of instruments supported by the file format in <i>arg2</i>.</p>
<p>For AF_QUERYTYPE_INSTPARAM, the following selectors are valid for <i>arg1</i>:</p>
<p>AF_QUERY_SUPPORTED</p>
<p>Request a boolean value indicating whether the file format in <i>arg2</i> supports instrument parameters.</p>
<p>AF_QUERY_ID_COUNT</p>
<p>Request an integer value indicating the number of instrument parameters supported by the file format in <i>arg2</i>.</p>
<p>AF_QUERY_IDS</p>
<p>Request an integer array containing the instrument parameter values for the file format in <i>arg2</i>.</p>
<p>AF_QUERY_TYPE</p>
<p>For the file format in <i>arg2</i>, request the type of the instrument parameter in <i>arg3</i>.</p>
<p>AF_QUERY_NAME</p>
<p>For the file format in <i>arg2</i>, request the name of the instrument parameter in <i>arg3</i>.</p>
<p>AF_QUERY_DEFAULT</p>
<p>For the file format in <i>arg2</i>, request the default value of the instrument parameter in <i>arg3</i>.</p> <h2>ERRORS</h2>
<p>afQuery can produce the following errors:</p>
<p>AF_BAD_QUERYTYPE</p>
<p>The query type is unsupported.</p>
<p>AF_BAD_QUERY</p>
<p>The arguments to the query are bad.</p> <h2>AUTHOR</h2>
<p>Michael Pruett &lt;michael@68k.org&gt;</p>
