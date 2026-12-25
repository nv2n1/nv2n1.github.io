---
title: "cmake-file-api(7)"
name: "cmake-file-api"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cmake-file-api/"
description: "cmake-file-api – CMake File-Based API"
---

<p>cmake-file-api – CMake File-Based API</p> <h2>INTRODUCTION</h2>
<p>CMake provides a file-based API that clients may use to get semantic information about the buildsystems CMake generates. Clients may use the API by writing query files to a specific location in a build tree to request zero or more Object Kinds. When CMake generates the buildsystem in that build tree it will read the query files and write reply files for the client to read.</p>
<p>The file-based API uses a <b>&lt;build&gt;/.cmake/api/</b> directory at the top of a build tree. The API is versioned to support changes to the layout of files within the API directory. API file layout versioning is orthogonal to the versioning of Object Kinds used in replies. This version of CMake supports only one API version, API v1.</p>
<p>Added in version 3.27: Projects may also submit queries for the current run using the <b>cmake_file_api()</b> &lt;#command:cmake_file_api&gt; command.</p>
 <h2>API V1</h2>
<p>API v1 is housed in the <b>&lt;build&gt;/.cmake/api/v1/</b> directory. It has the following subdirectories:</p> <dl> 
<dt><b><b>query/</b></b></dt> 
<dd>Holds query files written by clients. These may be v1 Shared Stateless Query Files, v1 Client Stateless Query Files, or v1 Client Stateful Query Files.</dd> 
<dt><b><b>reply/</b></b></dt> 
<dd>Holds reply files written by CMake when it runs to generate a build system. Clients may read reply files only when referenced by a reply index:</dd>
</dl> <dl> 
<dt><b><b>index-*.json</b></b></dt> 
<dd>A v1 Reply Index File written when CMake generates a build system.</dd> 
<dt><b><b>error-*.json</b></b></dt> 
<dd>Added in version 4.1.  <p>A v1 Reply Error Index written when CMake fails to generate a build system due to an error.</p> </dd>
</dl>
<p>Clients may look for and read a reply index at any time. Clients may optionally create the <b>reply/</b> directory at any time and monitor it for the appearance of a new reply index. CMake owns all reply files. Clients must never remove them.</p><p>Added in version 3.31: Users can add query files to <b>api/v1/query</b> inside the <b>CMAKE_CONFIG_DIR</b> &lt;#envvar:CMAKE_CONFIG_DIR&gt; to create user-wide queries for all CMake projects.</p>
 <h3>v1 Shared Stateless Query Files</h3>
<p>Shared stateless query files allow clients to share requests for major versions of the Object Kinds and get all requested versions recognized by the CMake that runs.</p>
<p>Clients may create shared requests by creating empty files in the <b>v1/query/</b> directory. The form is:</p> 
<pre>&lt;build&gt;/.cmake/api/v1/query/&lt;kind&gt;-v&lt;major&gt;
</pre>
<p>where <b>&lt;kind&gt;</b> is one of the Object Kinds, <b>-v</b> is literal, and <b>&lt;major&gt;</b> is the major version number.</p>
<p>Files of this form are stateless shared queries not owned by any specific client. Once created they should not be removed without external client coordination or human intervention.</p> <h3>v1 Client Stateless Query Files</h3>
<p>Client stateless query files allow clients to create owned requests for major versions of the Object Kinds and get all requested versions recognized by the CMake that runs.</p>
<p>Clients may create owned requests by creating empty files in client-specific query subdirectories. The form is:</p> 
<pre>&lt;build&gt;/.cmake/api/v1/query/client-&lt;client&gt;/&lt;kind&gt;-v&lt;major&gt;
</pre>
<p>where <b>client-</b> is literal, <b>&lt;client&gt;</b> is a string uniquely identifying the client, <b>&lt;kind&gt;</b> is one of the Object Kinds, <b>-v</b> is literal, and <b>&lt;major&gt;</b> is the major version number. Each client must choose a unique <b>&lt;client&gt;</b> identifier via its own means.</p>
<p>Files of this form are stateless queries owned by the client <b>&lt;client&gt;</b>. The owning client may remove them at any time.</p> <h3>v1 Client Stateful Query Files</h3>
<p>Stateful query files allow clients to request a list of versions of each of the Object Kinds and get only the most recent version recognized by the CMake that runs.</p>
<p>Clients may create owned stateful queries by creating <b>query.json</b> files in client-specific query subdirectories. The form is:</p> 
<pre>&lt;build&gt;/.cmake/api/v1/query/client-&lt;client&gt;/query.json
</pre>
<p>where <b>client-</b> is literal, <b>&lt;client&gt;</b> is a string uniquely identifying the client, and <b>query.json</b> is literal. Each client must choose a unique <b>&lt;client&gt;</b> identifier via its own means.</p>
<p><b>query.json</b> files are stateful queries owned by the client <b>&lt;client&gt;</b>. The owning client may update or remove them at any time. When a given client installation is updated it may then update the stateful query it writes to build trees to request newer object versions. This can be used to avoid asking CMake to generate multiple object versions unnecessarily.</p>
<p>Added in version 4.1: The <b>query.json</b> file is described in machine-readable form by <b>this JSON schema</b>.</p>

<p>A <b>query.json</b> file must contain a JSON object:</p> 
<pre>{
  &quot;requests&quot;: [
    { &quot;kind&quot;: &quot;&lt;kind&gt;&quot; , &quot;version&quot;: 1 },
    { &quot;kind&quot;: &quot;&lt;kind&gt;&quot; , &quot;version&quot;: { &quot;major&quot;: 1, &quot;minor&quot;: 2 } },
    { &quot;kind&quot;: &quot;&lt;kind&gt;&quot; , &quot;version&quot;: [2, 1] },
    { &quot;kind&quot;: &quot;&lt;kind&gt;&quot; , &quot;version&quot;: [2, { &quot;major&quot;: 1, &quot;minor&quot;: 2 }] },
    { &quot;kind&quot;: &quot;&lt;kind&gt;&quot; , &quot;version&quot;: 1, &quot;client&quot;: {} },
    { &quot;kind&quot;: &quot;...&quot; }
  ],
  &quot;client&quot;: {}
}
</pre>
<p>The members are:</p> <dl> 
<dt><b><b>requests</b></b></dt> 
<dd>A JSON array containing zero or more requests. Each request is a JSON object with members:</dd>
</dl> <dl> 
<dt><b><b>kind</b></b></dt> 
<dd>Specifies one of the Object Kinds to be included in the reply.</dd> 
<dt><b><b>version</b></b></dt> 
<dd>Indicates the version(s) of the object kind that the client understands. Versions have major and minor components following semantic version conventions. The value must be</dd>
</dl> <ul> <li>a JSON integer specifying a (non-negative) major version number, or</li> <li>a JSON object containing <b>major</b> and (optionally) <b>minor</b> members specifying non-negative integer version components, or</li> <li>a JSON array whose elements are each one of the above.</li>
</ul>
<dl> 
<dt><b><b>client</b></b></dt> 
<dd>Optional member reserved for use by the client. This value is preserved in the reply written for the client in the v1 Reply Index File but is otherwise ignored. Clients may use this to pass custom information with a request through to its reply.</dd>
</dl>
<p>For each requested object kind CMake will choose the <i>first</i> version that it recognizes for that kind among those listed in the request. The response will use the selected <i>major</i> version with the highest <i>minor</i> version known to the running CMake for that major version. Therefore clients should list all supported major versions in preferred order along with the minimal minor version required for each major version.</p>
<dl> 
<dt><b><b>client</b></b></dt> 
<dd>Optional member reserved for use by the client. This value is preserved in the reply written for the client in the v1 Reply Index File but is otherwise ignored. Clients may use this to pass custom information with a query through to its reply.</dd>
</dl><p>Other <b>query.json</b> top-level members are reserved for future use. If present they are ignored for forward compatibility.</p> <h3>v1 Reply Index File</h3>
<p>CMake writes an <b>index-*.json</b> file to the <b>v1/reply/</b> directory when it successfully generates a build system. Clients must read the reply index file first and may read other v1 Reply Files only by following references. The form of the reply index file name is:</p> 
<pre>&lt;build&gt;/.cmake/api/v1/reply/index-&lt;unspecified&gt;.json
</pre>
<p>where <b>index-</b> is literal and <b>&lt;unspecified&gt;</b> is an unspecified name selected by CMake. Whenever a new index file is generated it is given a new name and any old one is deleted. During the short time between these steps there may be multiple index files present; the one with the largest name in lexicographic order is the current index file.</p>
<p>Added in version 4.1: The reply index file is described in machine-readable form by <b>this JSON schema</b>.</p>

<p>The reply index file contains a JSON object:</p> 
<pre>{
  &quot;cmake&quot;: {
    &quot;version&quot;: {
      &quot;major&quot;: 3, &quot;minor&quot;: 14, &quot;patch&quot;: 0, &quot;suffix&quot;: &quot;&quot;,
      &quot;string&quot;: &quot;3.14.0&quot;, &quot;isDirty&quot;: false
    },
    &quot;paths&quot;: {
      &quot;cmake&quot;: &quot;/prefix/bin/cmake&quot;,
      &quot;ctest&quot;: &quot;/prefix/bin/ctest&quot;,
      &quot;cpack&quot;: &quot;/prefix/bin/cpack&quot;,
      &quot;root&quot;: &quot;/prefix/share/cmake-3.14&quot;
    },
    &quot;generator&quot;: {
      &quot;multiConfig&quot;: false,
      &quot;name&quot;: &quot;Unix Makefiles&quot;
    }
  },
  &quot;objects&quot;: [
    { &quot;kind&quot;: &quot;&lt;kind&gt;&quot;,
      &quot;version&quot;: { &quot;major&quot;: 1, &quot;minor&quot;: 0 },
      &quot;jsonFile&quot;: &quot;&lt;file&gt;&quot; },
    { &quot;...&quot;: &quot;...&quot; }
  ],
  &quot;reply&quot;: {
    &quot;&lt;kind&gt;-v&lt;major&gt;&quot;: { &quot;kind&quot;: &quot;&lt;kind&gt;&quot;,
                         &quot;version&quot;: { &quot;major&quot;: 1, &quot;minor&quot;: 0 },
                         &quot;jsonFile&quot;: &quot;&lt;file&gt;&quot; },
    &quot;&lt;unknown&gt;&quot;: { &quot;error&quot;: &quot;unknown query file&quot; },
    &quot;...&quot;: {},
    &quot;client-&lt;client&gt;&quot;: {
      &quot;&lt;kind&gt;-v&lt;major&gt;&quot;: { &quot;kind&quot;: &quot;&lt;kind&gt;&quot;,
                           &quot;version&quot;: { &quot;major&quot;: 1, &quot;minor&quot;: 0 },
                           &quot;jsonFile&quot;: &quot;&lt;file&gt;&quot; },
      &quot;&lt;unknown&gt;&quot;: { &quot;error&quot;: &quot;unknown query file&quot; },
      &quot;...&quot;: {},
      &quot;query.json&quot;: {
        &quot;requests&quot;: [ {}, {}, {} ],
        &quot;responses&quot;: [
          { &quot;kind&quot;: &quot;&lt;kind&gt;&quot;,
            &quot;version&quot;: { &quot;major&quot;: 1, &quot;minor&quot;: 0 },
            &quot;jsonFile&quot;: &quot;&lt;file&gt;&quot; },
          { &quot;error&quot;: &quot;unknown query file&quot; },
          { &quot;...&quot;: {} }
        ],
        &quot;client&quot;: {}
      }
    }
  }
}
</pre>
<p>The members are:</p> <dl> 
<dt><b><b>cmake</b></b></dt> 
<dd>A JSON object containing information about the instance of CMake that generated the reply. It contains members:</dd>
</dl> <dl> 
<dt><b><b>version</b></b></dt> 
<dd>A JSON object specifying the version of CMake with members:</dd>
</dl> <dl> 
<dt><b><b>major</b>, <b>minor</b>, <b>patch</b></b></dt> 
<dd>Integer values specifying the major, minor, and patch version components.</dd> 
<dt><b><b>suffix</b></b></dt> 
<dd>A string specifying the version suffix, if any, e.g. <b>g0abc3</b>.</dd> 
<dt><b><b>string</b></b></dt> 
<dd>A string specifying the full version in the format <b>&lt;major&gt;.&lt;minor&gt;.&lt;patch&gt;[-&lt;suffix&gt;]</b>.</dd> 
<dt><b><b>isDirty</b></b></dt> 
<dd>A boolean indicating whether the version was built from a version controlled source tree with local modifications.</dd>
</dl>
<dl> 
<dt><b><b>paths</b></b></dt> 
<dd>A JSON object specifying paths to things that come with CMake. It has members for <b>cmake</b>, <b>ctest</b>, and <b>cpack</b> whose values are JSON strings specifying the absolute path to each tool, represented with forward slashes. It also has a <b>root</b> member for the absolute path to the directory containing CMake resources like the <b>Modules/</b> directory (see <b>CMAKE_ROOT</b> &lt;#variable:CMAKE_ROOT&gt;).</dd> 
<dt><b><b>generator</b></b></dt> 
<dd>A JSON object describing the CMake generator used for the build. It has members:</dd>
</dl> <dl> 
<dt><b><b>multiConfig</b></b></dt> 
<dd>A boolean specifying whether the generator supports multiple output configurations.</dd> 
<dt><b><b>name</b></b></dt> 
<dd>A string specifying the name of the generator.</dd> 
<dt><b><b>platform</b></b></dt> 
<dd>If the generator supports <b>CMAKE_GENERATOR_PLATFORM</b> &lt;#variable:CMAKE_GENERATOR_PLATFORM&gt;, this is a string specifying the generator platform name.</dd>
</dl>
<dl> 
<dt><b><b>objects</b></b></dt> 
<dd>A JSON array listing all versions of all Object Kinds generated as part of the reply. Each array entry is a v1 Reply File Reference.</dd> 
<dt><b><b>reply</b></b></dt> 
<dd>A JSON object mirroring the content of the <b>query/</b> directory that CMake loaded to produce the reply. The members are of the form</dd>
</dl> <dl> 
<dt><b><b>&lt;kind&gt;-v&lt;major&gt;</b></b></dt> 
<dd>A member of this form appears for each of the v1 Shared Stateless Query Files that CMake recognized as a request for object kind <b>&lt;kind&gt;</b> with major version <b>&lt;major&gt;</b>. The value is</dd>
</dl> <ul> <li>a v1 Reply File Reference to the corresponding reply file for that object kind and version, or</li> <li>in a v1 Reply Error Index, a JSON object with a single <b>error</b> member containing a string with an error message.</li>
</ul>
<dl> 
<dt><b><b>&lt;unknown&gt;</b></b></dt> 
<dd>A member of this form appears for each of the v1 Shared Stateless Query Files that CMake did not recognize. The value is a JSON object with a single <b>error</b> member containing a string with an error message indicating that the query file is unknown.</dd> 
<dt><b><b>client-&lt;client&gt;</b></b></dt> 
<dd>A member of this form appears for each client-owned directory holding v1 Client Stateless Query Files. The value is a JSON object mirroring the content of the <b>query/client-&lt;client&gt;/</b> directory. The members are of the form:</dd>
</dl> <dl> 
<dt><b><b>&lt;kind&gt;-v&lt;major&gt;</b></b></dt> 
<dd>A member of this form appears for each of the v1 Client Stateless Query Files that CMake recognized as a request for object kind <b>&lt;kind&gt;</b> with major version <b>&lt;major&gt;</b>. The value is</dd>
</dl> <ul> <li>a v1 Reply File Reference to the corresponding reply file for that object kind and version, or</li> <li>in a v1 Reply Error Index, a JSON object with a single <b>error</b> member containing a string with an error message.</li>
</ul>
<dl> 
<dt><b><b>&lt;unknown&gt;</b></b></dt> 
<dd>A member of this form appears for each of the v1 Client Stateless Query Files that CMake did not recognize. The value is a JSON object with a single <b>error</b> member containing a string with an error message indicating that the query file is unknown.</dd> 
<dt><b><b>query.json</b></b></dt> 
<dd>This member appears for clients using v1 Client Stateful Query Files. If the <b>query.json</b> file failed to read or parse as a JSON object, this member is a JSON object with a single <b>error</b> member containing a string with an error message. Otherwise, this member is a JSON object mirroring the content of the <b>query.json</b> file. The members are:</dd>
</dl> <dl> 
<dt><b><b>client</b></b></dt> 
<dd>A copy of the <b>query.json</b> file <b>client</b> member, if it exists.</dd> 
<dt><b><b>requests</b></b></dt> 
<dd>A copy of the <b>query.json</b> file <b>requests</b> member, if it exists.</dd> 
<dt><b><b>responses</b></b></dt> 
<dd>If the <b>query.json</b> file <b>requests</b> member is missing or invalid, this member is a JSON object with a single <b>error</b> member containing a string with an error message. Otherwise, this member contains a JSON array with a response for each entry of the <b>requests</b> array, in the same order. Each response is</dd>
</dl> <ul> <li>a v1 Reply File Reference to the corresponding reply file for the requested object kind and selected version, or</li> <li>a JSON object with a single <b>error</b> member containing a string with an error message.</li>
</ul>
<p>After reading the reply index file, clients may read the other v1 Reply Files it references.</p> <h3>v1 Reply File Reference</h3>
<p>The reply index file represents each reference to another reply file using a JSON object with members:</p> <dl> 
<dt><b><b>kind</b></b></dt> 
<dd>A string specifying one of the Object Kinds.</dd> 
<dt><b><b>version</b></b></dt> 
<dd>A JSON object with members <b>major</b> and <b>minor</b> specifying integer version components of the object kind.</dd> 
<dt><b><b>jsonFile</b></b></dt> 
<dd>A JSON string specifying a path relative to the reply index file to another JSON file containing the object.</dd>
</dl><h3>v1 Reply Error Index</h3>
<p>Added in version 4.1.</p>

<p>CMake writes an <b>error-*.json</b> file to the <b>v1/reply/</b> directory when it fails to generate a build system. This reply error index follows the same naming pattern, syntax, and semantics of a v1 Reply Index File, with the following exceptions:</p> <ul> <li>The <b>index-</b> prefix is replaced by an <b>error-</b> prefix.</li> <li>When a new error index is generated, old index files are <i>not</i> deleted. If a v1 Reply Index File exists, it indexes replies from the most recent successful run. If multiple <b>index-*.json</b> and/or <b>error-*.json</b> files are present, the one with the largest name in lexicographic order, excluding the <b>index-</b> or <b>error-</b> prefix, is the current index.</li> <li>Only a subset of Object Kinds are provided:</li>
</ul> <dl> 
<dt><b>configureLog</b></dt> 
<dd>Added in version 4.1.  </dd>
</dl>
<p>Index entries for other object kinds contain an <b>error</b> message instead of a v1 Reply File Reference.</p><h3>v1 Reply Files</h3>
<p>Reply files containing specific Object Kinds are written by CMake. The names of these files are unspecified and must not be interpreted by clients. Clients must first read the v1 Reply Index File and follow references to the names of the desired response objects.</p>
<p>Reply files (including the index file) will never be replaced by files of the same name but different content. This allows a client to read the files concurrently with a running CMake that may generate a new reply. However, after generating a new reply CMake will attempt to remove reply files from previous runs that it did not just write. If a client attempts to read a reply file referenced by the index but finds the file missing, that means a concurrent CMake has generated a new reply. The client may simply start again by reading the new reply index file.</p> <h2>OBJECT KINDS</h2>
<p>The CMake file-based API reports semantic information about the build system using the following kinds of JSON objects. Each kind of object is versioned independently using semantic versioning with major and minor components. Every kind of object has the form:</p> 
<pre>{
  &quot;kind&quot;: &quot;&lt;kind&gt;&quot;,
  &quot;version&quot;: { &quot;major&quot;: 1, &quot;minor&quot;: 0 },
  &quot;...&quot;: {}
}
</pre>
<p>The <b>kind</b> member is a string specifying the object kind name. The <b>version</b> member is a JSON object with <b>major</b> and <b>minor</b> members specifying integer components of the object kind's version. Additional top-level members are specific to each object kind.</p> <h3>Object Kind &quot;codemodel&quot;</h3>
<p>The <b>codemodel</b> object kind describes the build system structure as modeled by CMake.</p>
<p>There is only one <b>codemodel</b> object major version, version 2. Version 1 does not exist to avoid confusion with that from <b><a href="/docs/linux/man/7-cmake-server/">cmake-server</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-server/">cmake-server</a>(7)&gt; mode.</p>
<p>Added in version 4.1: The <b>codemodel</b> object kind reply is described in machine-readable form by <b>this JSON schema</b>.</p>
 <h3>&quot;codemodel&quot; version 2</h3>
<p><b>codemodel</b> object version 2 is a JSON object:</p> 
<pre>{
  &quot;kind&quot;: &quot;codemodel&quot;,
  &quot;version&quot;: { &quot;major&quot;: 2, &quot;minor&quot;: 8 },
  &quot;paths&quot;: {
    &quot;source&quot;: &quot;/path/to/top-level-source-dir&quot;,
    &quot;build&quot;: &quot;/path/to/top-level-build-dir&quot;
  },
  &quot;configurations&quot;: [
    {
      &quot;name&quot;: &quot;Debug&quot;,
      &quot;directories&quot;: [
        {
          &quot;source&quot;: &quot;.&quot;,
          &quot;build&quot;: &quot;.&quot;,
          &quot;childIndexes&quot;: [ 1 ],
          &quot;projectIndex&quot;: 0,
          &quot;targetIndexes&quot;: [ 0 ],
          &quot;abstractTargetIndexes&quot;: [ 1 ],
          &quot;hasInstallRule&quot;: true,
          &quot;minimumCMakeVersion&quot;: {
            &quot;string&quot;: &quot;3.14&quot;
          },
          &quot;jsonFile&quot;: &quot;&lt;file&gt;&quot;
        },
        {
          &quot;source&quot;: &quot;sub&quot;,
          &quot;build&quot;: &quot;sub&quot;,
          &quot;parentIndex&quot;: 0,
          &quot;projectIndex&quot;: 0,
          &quot;targetIndexes&quot;: [ 1 ],
          &quot;abstractTargetIndexes&quot;: [ 0 ],
          &quot;minimumCMakeVersion&quot;: {
            &quot;string&quot;: &quot;3.14&quot;
          },
          &quot;jsonFile&quot;: &quot;&lt;file&gt;&quot;
        }
      ],
      &quot;projects&quot;: [
        {
          &quot;name&quot;: &quot;MyProject&quot;,
          &quot;directoryIndexes&quot;: [ 0, 1 ],
          &quot;targetIndexes&quot;: [ 0, 1 ],
          &quot;abstractTargetIndexes&quot;: [ 0, 1 ],
        }
      ],
      &quot;targets&quot;: [
        {
          &quot;name&quot;: &quot;MyExecutable&quot;,
          &quot;directoryIndex&quot;: 0,
          &quot;projectIndex&quot;: 0,
          &quot;jsonFile&quot;: &quot;&lt;file&gt;&quot;
        },
        {
          &quot;name&quot;: &quot;MyLibrary&quot;,
          &quot;directoryIndex&quot;: 1,
          &quot;projectIndex&quot;: 0,
          &quot;jsonFile&quot;: &quot;&lt;file&gt;&quot;
        }
      ]
      &quot;abstractTargets&quot;: [
        {
          &quot;name&quot;: &quot;MyImportedExecutable&quot;,
          &quot;directoryIndex&quot;: 1,
          &quot;projectIndex&quot;: 0,
          &quot;jsonFile&quot;: &quot;&lt;file&gt;&quot;
        },
        {
          &quot;name&quot;: &quot;MyPureInterfaceLibrary&quot;,
          &quot;directoryIndex&quot;: 0,
          &quot;projectIndex&quot;: 0,
          &quot;jsonFile&quot;: &quot;&lt;file&gt;&quot;
        }
      ]
    }
  ]
}
</pre>
<p>The members specific to <b>codemodel</b> objects are:</p> <dl> 
<dt><b><b>paths</b></b></dt> 
<dd>A JSON object containing members:</dd>
</dl> <dl> 
<dt><b><b>source</b></b></dt> 
<dd>A string specifying the absolute path to the top-level source directory, represented with forward slashes.</dd> 
<dt><b><b>build</b></b></dt> 
<dd>A string specifying the absolute path to the top-level build directory, represented with forward slashes.</dd>
</dl>
<dl> 
<dt><b><b>configurations</b></b></dt> 
<dd>A JSON array of entries corresponding to available build configurations. On single-configuration generators there is one entry for the value of the <b>CMAKE_BUILD_TYPE</b> &lt;#variable:CMAKE_BUILD_TYPE&gt; variable. For multi-configuration generators there is an entry for each configuration listed in the <b>CMAKE_CONFIGURATION_TYPES</b> &lt;#variable:CMAKE_CONFIGURATION_TYPES&gt; variable. Each entry is a JSON object containing members:</dd>
</dl> <dl> 
<dt><b><b>name</b></b></dt> 
<dd>A string specifying the name of the configuration, e.g. <b>Debug</b>.</dd> 
<dt><b><b>directories</b></b></dt> 
<dd>A JSON array of entries each corresponding to a build system directory whose source directory contains a <b>CMakeLists.txt</b> file. The first entry corresponds to the top-level directory. Each entry is a JSON object containing members:</dd>
</dl> <dl> 
<dt><b><b>source</b></b></dt> 
<dd>A string specifying the path to the source directory, represented with forward slashes. If the directory is inside the top-level source directory then the path is specified relative to that directory (with <b>.</b> for the top-level source directory itself). Otherwise the path is absolute.</dd> 
<dt><b><b>build</b></b></dt> 
<dd>A string specifying the path to the build directory, represented with forward slashes. If the directory is inside the top-level build directory then the path is specified relative to that directory (with <b>.</b> for the top-level build directory itself). Otherwise the path is absolute.</dd> 
<dt><b><b>parentIndex</b></b></dt> 
<dd>Optional member that is present when the directory is not top-level. The value is an unsigned integer 0-based index of another entry in the main <b>directories</b> array that corresponds to the parent directory that added this directory as a subdirectory.</dd> 
<dt><b><b>childIndexes</b></b></dt> 
<dd>Optional member that is present when the directory has subdirectories. The value is a JSON array of entries corresponding to child directories created by the <b>add_subdirectory()</b> &lt;#command:add_subdirectory&gt; or <b>subdirs()</b> &lt;#command:subdirs&gt; command. Each entry is an unsigned integer 0-based index of another entry in the main <b>directories</b> array.</dd> 
<dt><b><b>projectIndex</b></b></dt> 
<dd>An unsigned integer 0-based index into the main <b>projects</b> array indicating the build system project to which the this directory belongs.</dd> 
<dt><b><b>targetIndexes</b></b></dt> 
<dd>Optional member that is present when the directory itself has build system targets, excluding those belonging to subdirectories. The value is a JSON array of entries corresponding to the build system targets. Each entry is an unsigned integer 0-based index into the main <b>targets</b> array.</dd> 
<dt><b><b>abstractTargetIndexes</b></b></dt> 
<dd>Optional member that is present when the directory itself has abstract targets, excluding those belonging to subdirectories. The value is a JSON array of entries corresponding to the abstract targets. Each entry is an unsigned integer 0-based index into the main <b>abstractTargets</b> array. <p>This field was added in codemodel version 2.9.</p> </dd> 
<dt><b><b>minimumCMakeVersion</b></b></dt> 
<dd>Optional member present when a minimum required version of CMake is known for the directory. This is the <b>&lt;min&gt;</b> version given to the most local call to the <b>cmake_minimum_required(VERSION)</b> &lt;#command:cmake_minimum_required&gt; command in the directory itself or one of its ancestors. The value is a JSON object with one member:</dd>
</dl> <dl> 
<dt><b><b>string</b></b></dt> 
<dd>A string specifying the minimum required version in the format:</dd>
</dl> 
<pre>&lt;major&gt;.&lt;minor&gt;[.&lt;patch&gt;[.&lt;tweak&gt;]][&lt;suffix&gt;]
</pre>
<p>Each component is an unsigned integer and the suffix may be an arbitrary string.</p>
<dl> 
<dt><b><b>hasInstallRule</b></b></dt> 
<dd>Optional member that is present with boolean value <b>true</b> when the directory or one of its subdirectories contains any <b>install()</b> &lt;#command:install&gt; rules, i.e. whether a <b>make install</b> or equivalent rule is available.</dd> 
<dt><b><b>jsonFile</b></b></dt> 
<dd>A JSON string specifying a path relative to the codemodel file to another JSON file containing a &quot;codemodel&quot; version 2 &quot;directory&quot; object. <p>This field was added in codemodel version 2.3.</p> </dd>
</dl>
<dl> 
<dt><b><b>projects</b></b></dt> 
<dd>A JSON array of entries corresponding to the top-level project and sub-projects defined in the build system. Each (sub-)project corresponds to a source directory whose <b>CMakeLists.txt</b> file calls the <b>project()</b> &lt;#command:project&gt; command with a project name different from its parent directory. The first entry corresponds to the top-level project. <p>Each entry is a JSON object containing members:</p> </dd>
</dl> <dl> 
<dt><b><b>name</b></b></dt> 
<dd>A string specifying the name given to the <b>project()</b> &lt;#command:project&gt; command.</dd> 
<dt><b><b>parentIndex</b></b></dt> 
<dd>Optional member that is present when the project is not top-level. The value is an unsigned integer 0-based index of another entry in the main <b>projects</b> array that corresponds to the parent project that added this project as a sub-project.</dd> 
<dt><b><b>childIndexes</b></b></dt> 
<dd>Optional member that is present when the project has sub-projects. The value is a JSON array of entries corresponding to the sub-projects. Each entry is an unsigned integer 0-based index of another entry in the main <b>projects</b> array.</dd> 
<dt><b><b>directoryIndexes</b></b></dt> 
<dd>A JSON array of entries corresponding to build system directories that are part of the project. The first entry corresponds to the top-level directory of the project. Each entry is an unsigned integer 0-based index into the main <b>directories</b> array.</dd> 
<dt><b><b>targetIndexes</b></b></dt> 
<dd>Optional member that is present when the project itself has build system targets, excluding those belonging to sub-projects. The value is a JSON array of entries corresponding to the build system targets. Each entry is an unsigned integer 0-based index into the main <b>targets</b> array.</dd> 
<dt><b><b>abstractTargetIndexes</b></b></dt> 
<dd>Optional member that is present when the project itself has abstract targets, excluding those belonging to sub-projects. The value is a JSON array of entries corresponding to the abstract targets. Each entry is an unsigned integer 0-based index into the main <b>abstractTargets</b> array. <p>This field was added in codemodel version 2.9.</p> </dd>
</dl>
<dl> 
<dt><b><b>targets</b></b></dt> 
<dd>A JSON array of entries corresponding to the build system targets. Such targets are created by calls to <b>add_executable()</b> &lt;#command:add_executable&gt;, <b>add_library()</b> &lt;#command:add_library&gt;, and <b>add_custom_target()</b> &lt;#command:add_custom_target&gt;, excluding imported targets and interface libraries that do not generate any build rules. Each entry is a JSON object containing members:</dd>
</dl> <dl> 
<dt><b><b>name</b></b></dt> 
<dd>A string specifying the target name.</dd> 
<dt><b><b>id</b></b></dt> 
<dd>A string uniquely identifying the target. This matches the <b>id</b> field in the file referenced by <b>jsonFile</b>.</dd> 
<dt><b><b>directoryIndex</b></b></dt> 
<dd>An unsigned integer 0-based index into the main <b>directories</b> array indicating the build system directory in which the target is defined.</dd> 
<dt><b><b>projectIndex</b></b></dt> 
<dd>An unsigned integer 0-based index into the main <b>projects</b> array indicating the build system project in which the target is defined.</dd> 
<dt><b><b>jsonFile</b></b></dt> 
<dd>A JSON string specifying a path relative to the codemodel file to another JSON file containing a &quot;codemodel&quot; version 2 &quot;target&quot; object.</dd>
</dl>
<dl> 
<dt><b><b>abstractTargets</b></b></dt> 
<dd>A JSON array of entries corresponding to targets that are not present in the build system. These are imported targets or interface libraries created by calls to <b>add_executable()</b> &lt;#command:add_executable&gt; or <b>add_library()</b> &lt;#command:add_library&gt;. In the case of interface libraries, only those that are not part of the build system are included in this array. Interface libraries that do participate in the build system will be included in the <b>targets</b> array instead. <p>Each entry is a JSON object containing members:</p> </dd>
</dl> <dl> 
<dt><b><b>name</b></b></dt> 
<dd>A string specifying the target name.</dd> 
<dt><b><b>id</b></b></dt> 
<dd>A string uniquely identifying the target. This matches the <b>id</b> field in the file referenced by <b>jsonFile</b>.</dd> 
<dt><b><b>directoryIndex</b></b></dt> 
<dd>An unsigned integer 0-based index into the main <b>directories</b> array indicating the build system directory in which the target is defined.</dd> 
<dt><b><b>projectIndex</b></b></dt> 
<dd>An unsigned integer 0-based index into the main <b>projects</b> array indicating the build system project in which the target is defined.</dd> 
<dt><b><b>jsonFile</b></b></dt> 
<dd>A JSON string specifying a path relative to the codemodel file to another JSON file containing a &quot;codemodel&quot; version 2 &quot;target&quot; object.</dd>
</dl>
<p>This field was added in codemodel version 2.9.</p>
<h3>&quot;codemodel&quot; version 2 &quot;directory&quot; object</h3>
<p>Added in version 4.1: The <b>directory</b> object reply is described in machine-readable form by <b>this JSON schema</b>.</p>

<p>A codemodel &quot;directory&quot; object is referenced by a &quot;codemodel&quot; version 2 object's <b>directories</b> array. Each &quot;directory&quot; object is a JSON object with members:</p> <dl> 
<dt><b><b>codemodelVersion</b></b></dt> 
<dd>This specifies the codemodel version this file is part of. It will match the <b>version</b> field of the codemodel object kind that references this file. It is a JSON object with the following members:</dd>
</dl> <dl> 
<dt><b><b>major</b></b></dt> 
<dd>The codemodel major version.</dd> 
<dt><b><b>minor</b></b></dt> 
<dd>The codemodel minor version.</dd>
</dl>
<p>This field was added in codemodel version 2.9.</p>
<dl> 
<dt><b><b>paths</b></b></dt> 
<dd>A JSON object containing members:</dd>
</dl> <dl> 
<dt><b><b>source</b></b></dt> 
<dd>A string specifying the path to the source directory, represented with forward slashes. If the directory is inside the top-level source directory then the path is specified relative to that directory (with <b>.</b> for the top-level source directory itself). Otherwise the path is absolute.</dd> 
<dt><b><b>build</b></b></dt> 
<dd>A string specifying the path to the build directory, represented with forward slashes. If the directory is inside the top-level build directory then the path is specified relative to that directory (with <b>.</b> for the top-level build directory itself). Otherwise the path is absolute.</dd>
</dl>
<dl> 
<dt><b><b>installers</b></b></dt> 
<dd>A JSON array of entries corresponding to <b>install()</b> &lt;#command:install&gt; rules. Each entry is a JSON object containing members:</dd>
</dl> <dl> 
<dt><b><b>component</b></b></dt> 
<dd>A string specifying the component selected by the corresponding <b>install()</b> &lt;#command:install&gt; command invocation.</dd> 
<dt><b><b>destination</b></b></dt> 
<dd>Optional member that is present for specific <b>type</b> values below. The value is a string specifying the install destination path. The path may be absolute or relative to the install prefix.</dd> 
<dt><b><b>paths</b></b></dt> 
<dd>Optional member that is present for specific <b>type</b> values below. The value is a JSON array of entries corresponding to the paths (files or directories) to be installed. Each entry is one of:</dd>
</dl> <ul> <li>A string specifying the path from which a file or directory is to be installed. The portion of the path not preceded by a <b>/</b> also specifies the path (name) to which the file or directory is to be installed under the destination.</li> <li>A JSON object with members:</li>
</ul> <dl> 
<dt><b><b>from</b></b></dt> 
<dd>A string specifying the path from which a file or directory is to be installed.</dd> 
<dt><b><b>to</b></b></dt> 
<dd>A string specifying the path to which the file or directory is to be installed under the destination.</dd>
</dl>
<p>In both cases the paths are represented with forward slashes. If the &quot;from&quot; path is inside the top-level directory documented by the corresponding <b>type</b> value, then the path is specified relative to that directory. Otherwise the path is absolute.</p>
<dl> 
<dt><b><b>type</b></b></dt> 
<dd>A string specifying the type of installation rule. The value is one of the following, with some variants providing additional members:</dd>
</dl> <dl> 
<dt><b><b>file</b></b></dt> 
<dd>An <b>install(FILES)</b> &lt;#files&gt; or <b>install(PROGRAMS)</b> &lt;#programs&gt; call. The <b>destination</b> and <b>paths</b> members are populated, with paths under the top-level <i>source</i> directory expressed relative to it. The <b>isOptional</b> member may exist. This type has no additional members.</dd> 
<dt><b><b>directory</b></b></dt> 
<dd>An <b>install(DIRECTORY)</b> &lt;#directory&gt; call. The <b>destination</b> and <b>paths</b> members are populated, with paths under the top-level <i>source</i> directory expressed relative to it. The <b>isOptional</b> member may exist. This type has no additional members.</dd> 
<dt><b><b>target</b></b></dt> 
<dd>An <b>install(TARGETS)</b> &lt;#targets&gt; call. The <b>destination</b> and <b>paths</b> members are populated, with paths under the top-level <i>build</i> directory expressed relative to it. The <b>isOptional</b> member may exist. This type has additional members <b>targetId</b>, <b>targetIndex</b>, <b>targetIsImportLibrary</b>, and <b>targetInstallNamelink</b>.</dd> 
<dt><b><b>export</b></b></dt> 
<dd>An <b>install(EXPORT)</b> &lt;#export&gt; call. The <b>destination</b> and <b>paths</b> members are populated, with paths under the top-level <i>build</i> directory expressed relative to it. The <b>paths</b> entries refer to files generated automatically by CMake for installation, and their actual values are considered private implementation details. This type has additional members <b>exportName</b> and <b>exportTargets</b>.</dd> 
<dt><b><b>script</b></b></dt> 
<dd>An <b>install(SCRIPT)</b> &lt;#script&gt; call. This type has additional member <b>scriptFile</b>.</dd> 
<dt><b><b>code</b></b></dt> 
<dd>An <b>install(CODE)</b> &lt;#code&gt; call. This type has no additional members.</dd> 
<dt><b><b>importedRuntimeArtifacts</b></b></dt> 
<dd>An <b>install(IMPORTED_RUNTIME_ARTIFACTS)</b> &lt;#imported-runtime-artifacts&gt; call. The <b>destination</b> member is populated. The <b>isOptional</b> member may exist. This type has no additional members.</dd> 
<dt><b><b>runtimeDependencySet</b></b></dt> 
<dd>An <b>install(RUNTIME_DEPENDENCY_SET)</b> &lt;#runtime-dependency-set&gt; call or an <b>install(TARGETS)</b> &lt;#targets&gt; call with <b>RUNTIME_DEPENDENCIES</b>. The <b>destination</b> member is populated. This type has additional members <b>runtimeDependencySetName</b> and <b>runtimeDependencySetType</b>.</dd> 
<dt><b><b>fileSet</b></b></dt> 
<dd>An <b>install(TARGETS)</b> &lt;#targets&gt; call with <b>FILE_SET</b>. The <b>destination</b> and <b>paths</b> members are populated. The <b>isOptional</b> member may exist. This type has additional members <b>fileSetName</b>, <b>fileSetType</b>, <b>fileSetDirectories</b>, and <b>fileSetTarget</b>. <p>This type was added in codemodel version 2.4.</p> </dd> 
<dt><b><b>cxxModuleBmi</b></b></dt> 
<dd>An <b>install(TARGETS)</b> &lt;#targets&gt; call with <b>CXX_MODULES_BMI</b>. The <b>destination</b> member is populated and the <b>isOptional</b> member may exist. This type has an additional <b>cxxModuleBmiTarget</b> member. <p>This type was added in codemodel version 2.5.</p> </dd>
</dl>
<dl> 
<dt><b><b>isExcludeFromAll</b></b></dt> 
<dd>Optional member that is present with boolean value <b>true</b> when <b>install()</b> &lt;#command:install&gt; is called with the <b>EXCLUDE_FROM_ALL</b> option.</dd> 
<dt><b><b>isForAllComponents</b></b></dt> 
<dd>Optional member that is present with boolean value <b>true</b> when <b>install(SCRIPT|CODE)</b> &lt;#command:install&gt; is called with the <b>ALL_COMPONENTS</b> option.</dd> 
<dt><b><b>isOptional</b></b></dt> 
<dd>Optional member that is present with boolean value <b>true</b> when <b>install()</b> &lt;#command:install&gt; is called with the <b>OPTIONAL</b> option. This is allowed when <b>type</b> is <b>file</b>, <b>directory</b>, or <b>target</b>.</dd> 
<dt><b><b>targetId</b></b></dt> 
<dd>Optional member that is present when <b>type</b> is <b>target</b>. The value is a string uniquely identifying the target to be installed. This matches the <b>id</b> member of the target in the main &quot;codemodel&quot; object's <b>targets</b> array.</dd> 
<dt><b><b>targetIndex</b></b></dt> 
<dd>Optional member that is present when <b>type</b> is <b>target</b>. The value is an unsigned integer 0-based index into the main &quot;codemodel&quot; object's <b>targets</b> array for the target to be installed.</dd> 
<dt><b><b>targetIsImportLibrary</b></b></dt> 
<dd>Optional member that is present when <b>type</b> is <b>target</b> and the installer is for a Windows DLL import library file or for an AIX linker import file. If present, it has boolean value <b>true</b>.</dd> 
<dt><b><b>targetInstallNamelink</b></b></dt> 
<dd>Optional member that is present when <b>type</b> is <b>target</b> and the installer corresponds to a target that may use symbolic links to implement the <b>VERSION</b> &lt;#prop_tgt:VERSION&gt; and <b>SOVERSION</b> &lt;#prop_tgt:SOVERSION&gt; target properties. The value is a string indicating how the installer is supposed to handle the symlinks: <b>skip</b> means the installer should skip the symlinks and install only the real file, and <b>only</b> means the installer should install only the symlinks and not the real file. In all cases the <b>paths</b> member lists what it actually installs.</dd> 
<dt><b><b>exportName</b></b></dt> 
<dd>Optional member that is present when <b>type</b> is <b>export</b>. The value is a string specifying the name of the export.</dd> 
<dt><b><b>exportTargets</b></b></dt> 
<dd>Optional member that is present when <b>type</b> is <b>export</b>. The value is a JSON array of entries corresponding to the targets included in the export. Each entry is a JSON object with members:</dd>
</dl> <dl> 
<dt><b><b>id</b></b></dt> 
<dd>A string uniquely identifying the target. This matches the <b>id</b> member of the target in the main &quot;codemodel&quot; object's <b>targets</b> array.</dd> 
<dt><b><b>index</b></b></dt> 
<dd>An unsigned integer 0-based index into the main &quot;codemodel&quot; object's <b>targets</b> array for the target.</dd>
</dl>
<dl> 
<dt><b><b>runtimeDependencySetName</b></b></dt> 
<dd>Optional member that is present when <b>type</b> is <b>runtimeDependencySet</b> and the installer was created by an <b>install(RUNTIME_DEPENDENCY_SET)</b> &lt;#runtime-dependency-set&gt; call. The value is a string specifying the name of the runtime dependency set that was installed.</dd> 
<dt><b><b>runtimeDependencySetType</b></b></dt> 
<dd>Optional member that is present when <b>type</b> is <b>runtimeDependencySet</b>. The value is a string with one of the following values:</dd>
</dl> <dl> 
<dt><b><b>library</b></b></dt> 
<dd>Indicates that this installer installs dependencies that are not macOS frameworks.</dd> 
<dt><b><b>framework</b></b></dt> 
<dd>Indicates that this installer installs dependencies that are macOS frameworks.</dd>
</dl>
<dl> 
<dt><b><b>fileSetName</b></b></dt> 
<dd>Optional member that is present when <b>type</b> is <b>fileSet</b>. The value is a string with the name of the file set. <p>This field was added in codemodel version 2.4.</p> </dd> 
<dt><b><b>fileSetType</b></b></dt> 
<dd>Optional member that is present when <b>type</b> is <b>fileSet</b>. The value is a string with the type of the file set. <p>This field was added in codemodel version 2.4.</p> </dd> 
<dt><b><b>fileSetDirectories</b></b></dt> 
<dd>Optional member that is present when <b>type</b> is <b>fileSet</b>. The value is a list of strings with the file set's base directories (determined by genex-evaluation of <b>HEADER_DIRS</b> &lt;#prop_tgt:HEADER_DIRS&gt; or <b>HEADER_DIRS_&lt;NAME&gt;</b> &lt;#prop_tgt:HEADER_DIRS_&lt;NAME&gt;&gt;). <p>This field was added in codemodel version 2.4.</p> </dd> 
<dt><b><b>fileSetTarget</b></b></dt> 
<dd>Optional member that is present when <b>type</b> is <b>fileSet</b>. The value is a JSON object with members:</dd>
</dl> <dl> 
<dt><b><b>id</b></b></dt> 
<dd>A string uniquely identifying the target. This matches the <b>id</b> member of the target in the main &quot;codemodel&quot; object's <b>targets</b> array.</dd> 
<dt><b><b>index</b></b></dt> 
<dd>An unsigned integer 0-based index into the main &quot;codemodel&quot; object's <b>targets</b> array for the target.</dd>
</dl>
<p>This field was added in codemodel version 2.4.</p>
<dl> 
<dt><b><b>cxxModuleBmiTarget</b></b></dt> 
<dd>Optional member that is present when <b>type</b> is <b>cxxModuleBmi</b>. The value is a JSON object with members:</dd>
</dl> <dl> 
<dt><b><b>id</b></b></dt> 
<dd>A string uniquely identifying the target. This matches the <b>id</b> member of the target in the main &quot;codemodel&quot; object's <b>targets</b> array.</dd> 
<dt><b><b>index</b></b></dt> 
<dd>An unsigned integer 0-based index into the main &quot;codemodel&quot; object's <b>targets</b> array for the target.</dd>
</dl>
<p>This field was added in codemodel version 2.5.</p>
<dl> 
<dt><b><b>scriptFile</b></b></dt> 
<dd>Optional member that is present when <b>type</b> is <b>script</b>. The value is a string specifying the path to the script file on disk, represented with forward slashes. If the file is inside the top-level source directory then the path is specified relative to that directory. Otherwise the path is absolute.</dd> 
<dt><b><b>backtrace</b></b></dt> 
<dd>Optional member that is present when a CMake language backtrace to the <b>install()</b> &lt;#command:install&gt; or other command invocation that added this installer is available. The value is an unsigned integer 0-based index into the <b>backtraceGraph</b> member's <b>nodes</b> array.</dd>
</dl>
<dl> 
<dt><b><b>backtraceGraph</b></b></dt> 
<dd>A &quot;codemodel&quot; version 2 &quot;backtrace graph&quot; whose nodes are referenced from <b>backtrace</b> members elsewhere in this &quot;directory&quot; object.</dd>
</dl><h3>&quot;codemodel&quot; version 2 &quot;target&quot; object</h3>
<p>Added in version 4.1: The <b>target</b> object reply is described in machine-readable form by <b>this JSON schema</b>.</p>

<p>A codemodel &quot;target&quot; object is referenced by a &quot;codemodel&quot; version 2 object's <b>targets</b> array. Each &quot;target&quot; object is a JSON object with members:</p> <dl> 
<dt><b><b>codemodelVersion</b></b></dt> 
<dd>This specifies the codemodel version this file is part of. It will match the <b>version</b> field of the codemodel object kind that references this file. It is a JSON object with the following members:</dd>
</dl> <dl> 
<dt><b><b>major</b></b></dt> 
<dd>The codemodel major version.</dd> 
<dt><b><b>minor</b></b></dt> 
<dd>The codemodel minor version.</dd>
</dl>
<p>This field was added in codemodel version 2.9.</p>
<dl> 
<dt><b><b>name</b></b></dt> 
<dd>A string specifying the logical name of the target.</dd> 
<dt><b><b>id</b></b></dt> 
<dd>A string uniquely identifying the target. The format is unspecified and should not be interpreted by clients.</dd> 
<dt><b><b>type</b></b></dt> 
<dd>A string specifying the type of the target. The value is one of <b>EXECUTABLE</b>, <b>STATIC_LIBRARY</b>, <b>SHARED_LIBRARY</b>, <b>MODULE_LIBRARY</b>, <b>OBJECT_LIBRARY</b>, <b>INTERFACE_LIBRARY</b>, or <b>UTILITY</b>.</dd> 
<dt><b><b>imported</b></b></dt> 
<dd>Optional member that is present with boolean value <b>true</b> if the target is an imported target. <p>This field was added in codemodel version 2.9.</p> </dd> 
<dt><b><b>local</b></b></dt> 
<dd>Optional member that is present with boolean value <b>true</b> if the target is only defined with local scope rather than being a global target. Currently, only imported targets will potentially have this field. <p>This field was added in codemodel version 2.9.</p> </dd> 
<dt><b><b>abstract</b></b></dt> 
<dd>Optional member that is present with boolean value <b>true</b> if the target is an abstract target. Abstract targets are not part of the build system, they only exist to describe dependencies or to provide usage requirements to targets that link to them. Examples include imported targets and interface libraries that have no generated sources. Abstract targets cannot be built, so they should not be presented to the user as a buildable target. <p>This field was added in codemodel version 2.9. Abstract targets were not included in codemodel version 2.8 and earlier.</p> </dd> 
<dt><b><b>symbolic</b></b></dt> 
<dd>Optional member that is present with boolean value <b>true</b> if the target is <b>SYMBOLIC</b> &lt;#prop_tgt:SYMBOLIC&gt;. Symbolic targets are created by calls to <b>add_library(INTERFACE SYMBOLIC)</b> &lt;#interface-symbolic&gt;, and are also abstract targets that are not part of the build system. <p>This field was added in codemodel version 2.9. Symbolic targets were not included in codemodel version 2.8 and earlier.</p> </dd> 
<dt><b><b>backtrace</b></b></dt> 
<dd>Optional member that is present when a CMake language backtrace to the command in the source code that created the target is available. The value is an unsigned integer 0-based index into the <b>backtraceGraph</b> member's <b>nodes</b> array.</dd> 
<dt><b><b>folder</b></b></dt> 
<dd>Optional member that is present when the <b>FOLDER</b> &lt;#prop_tgt:FOLDER&gt; target property is set. The value is a JSON object with one member:</dd>
</dl> <dl> 
<dt><b><b>name</b></b></dt> 
<dd>A string specifying the name of the target folder.</dd>
</dl>
<dl> 
<dt><b><b>paths</b></b></dt> 
<dd>A JSON object containing members:</dd>
</dl> <dl> 
<dt><b><b>source</b></b></dt> 
<dd>A string specifying the path to the target's source directory, represented with forward slashes. If the directory is inside the top-level source directory then the path is specified relative to that directory (with <b>.</b> for the top-level source directory itself). Otherwise the path is absolute.</dd> 
<dt><b><b>build</b></b></dt> 
<dd>A string specifying the path to the target's build directory, represented with forward slashes. If the directory is inside the top-level build directory then the path is specified relative to that directory (with <b>.</b> for the top-level build directory itself). Otherwise the path is absolute.</dd>
</dl>
<dl> 
<dt><b><b>nameOnDisk</b></b></dt> 
<dd>Optional member that is present for executable and library targets that are linked or archived into a single primary artifact. The value is a string specifying the file name of that artifact on disk.</dd> 
<dt><b><b>artifacts</b></b></dt> 
<dd>Optional member that is present for executable and library targets that produce artifacts on disk meant for consumption by dependents. The value is a JSON array of entries corresponding to the artifacts. Each entry is a JSON object containing one member:</dd>
</dl> <dl> 
<dt><b><b>path</b></b></dt> 
<dd>A string specifying the path to the file on disk, represented with forward slashes. If the file is inside the top-level build directory then the path is specified relative to that directory. Otherwise the path is absolute.</dd>
</dl>
<dl> 
<dt><b><b>isGeneratorProvided</b></b></dt> 
<dd>Optional member that is present with boolean value <b>true</b> if the target is provided by CMake's build system generator rather than by a command in the source code.</dd> 
<dt><b><b>install</b></b></dt> 
<dd>Optional member that is present when the target has an <b>install()</b> &lt;#command:install&gt; rule. The value is a JSON object with members:</dd>
</dl> <dl> 
<dt><b><b>prefix</b></b></dt> 
<dd>A JSON object specifying the installation prefix. It has one member:</dd>
</dl> <dl> 
<dt><b><b>path</b></b></dt> 
<dd>A string specifying the value of <b>CMAKE_INSTALL_PREFIX</b> &lt;#variable:CMAKE_INSTALL_PREFIX&gt;.</dd>
</dl>
<dl> 
<dt><b><b>destinations</b></b></dt> 
<dd>A JSON array of entries specifying an install destination path. Each entry is a JSON object with members:</dd>
</dl> <dl> 
<dt><b><b>path</b></b></dt> 
<dd>A string specifying the install destination path. The path may be absolute or relative to the install prefix.</dd> 
<dt><b><b>backtrace</b></b></dt> 
<dd>Optional member that is present when a CMake language backtrace to the <b>install()</b> &lt;#command:install&gt; command invocation that specified this destination is available. The value is an unsigned integer 0-based index into the <b>backtraceGraph</b> member's <b>nodes</b> array.</dd>
</dl>
<dl> 
<dt><b><b>launchers</b></b></dt> 
<dd>Optional member that is present on executable targets that have at least one launcher specified by the project. The value is a JSON array of entries corresponding to the specified launchers. Each entry is a JSON object with members:</dd>
</dl> <dl> 
<dt><b><b>command</b></b></dt> 
<dd>A string specifying the path to the launcher on disk, represented with forward slashes. If the file is inside the top-level source directory then the path is specified relative to that directory.</dd> 
<dt><b><b>arguments</b></b></dt> 
<dd>Optional member that is present when the launcher command has arguments preceding the executable to be launched. The value is a JSON array of strings representing the arguments.</dd> 
<dt><b><b>type</b></b></dt> 
<dd>A string specifying the type of launcher. The value is one of the following:</dd>
</dl> <dl> 
<dt><b><b>emulator</b></b></dt> 
<dd>An emulator for the target platform when cross-compiling. See the <b>CROSSCOMPILING_EMULATOR</b> &lt;#prop_tgt:CROSSCOMPILING_EMULATOR&gt; target property.</dd> 
<dt><b><b>test</b></b></dt> 
<dd>A start program for the execution of tests. See the <b>TEST_LAUNCHER</b> &lt;#prop_tgt:TEST_LAUNCHER&gt; target property.</dd>
</dl>
<p>This field was added in codemodel version 2.7.</p>
<dl> 
<dt><b><b>link</b></b></dt> 
<dd>Optional member that is present for non-imported executables and shared library targets that link into a runtime binary. The value is a JSON object with members describing the link step:</dd>
</dl> <dl> 
<dt><b><b>language</b></b></dt> 
<dd>A string specifying the language (e.g. <b>C</b>, <b>CXX</b>, <b>Fortran</b>) of the toolchain is used to invoke the linker.</dd> 
<dt><b><b>commandFragments</b></b></dt> 
<dd>Optional member that is present when fragments of the link command line invocation are available. The value is a JSON array of entries specifying ordered fragments. Each entry is a JSON object with members:</dd>
</dl> <dl> 
<dt><b><b>fragment</b></b></dt> 
<dd>A string specifying a fragment of the link command line invocation. The value is encoded in the build system's native shell format.</dd> 
<dt><b><b>role</b></b></dt> 
<dd>A string specifying the role of the fragment's content:</dd>
</dl> <ul> <li><b>flags</b>: link flags.</li> <li><b>libraries</b>: link library file paths or flags.</li> <li><b>libraryPath</b>: library search path flags.</li> <li><b>frameworkPath</b>: macOS framework search path flags.</li>
</ul>
<dl> 
<dt><b><b>backtrace</b></b></dt> 
<dd>Optional member that is present when a CMake language backtrace to the <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt;, <b>target_link_options()</b> &lt;#command:target_link_options&gt;, or other command invocation that added this link fragment is available. The value is an unsigned integer 0-based index into the <b>backtraceGraph</b> member's <b>nodes</b> array.</dd>
</dl>
<dl> 
<dt><b><b>lto</b></b></dt> 
<dd>Optional member that is present with boolean value <b>true</b> when link-time optimization (a.k.a. interprocedural optimization or link-time code generation) is enabled.</dd> 
<dt><b><b>sysroot</b></b></dt> 
<dd>Optional member that is present when the <b>CMAKE_SYSROOT_LINK</b> &lt;#variable:CMAKE_SYSROOT_LINK&gt; or <b>CMAKE_SYSROOT</b> &lt;#variable:CMAKE_SYSROOT&gt; variable is defined. The value is a JSON object with one member:</dd>
</dl> <dl> 
<dt><b><b>path</b></b></dt> 
<dd>A string specifying the absolute path to the sysroot, represented with forward slashes.</dd>
</dl>
<dl> 
<dt><b><b>archive</b></b></dt> 
<dd>Optional member that is present for non-imported static library targets. The value is a JSON object with members describing the archive step:</dd>
</dl> <dl> 
<dt><b><b>commandFragments</b></b></dt> 
<dd>Optional member that is present when fragments of the archiver command line invocation are available. The value is a JSON array of entries specifying the fragments. Each entry is a JSON object with members:</dd>
</dl> <dl> 
<dt><b><b>fragment</b></b></dt> 
<dd>A string specifying a fragment of the archiver command line invocation. The value is encoded in the build system's native shell format.</dd> 
<dt><b><b>role</b></b></dt> 
<dd>A string specifying the role of the fragment's content:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>flags</b>: archiver flags.</dd>
</dl>
<dl> 
<dt><b><b>lto</b></b></dt> 
<dd>Optional member that is present with boolean value <b>true</b> when link-time optimization (a.k.a. interprocedural optimization or link-time code generation) is enabled.</dd>
</dl>
<dl> 
<dt><b><b>debugger</b></b></dt> 
<dd>Optional member that is present when the target has one of the following fields set. The value is a JSON object of entries corresponding to debugger specific values set. <p>This field was added in codemodel version 2.8.</p> </dd>
</dl> <dl> 
<dt><b><b>workingDirectory</b></b></dt> 
<dd>Optional member that is present when the <b>DEBUGGER_WORKING_DIRECTORY</b> &lt;#prop_tgt:DEBUGGER_WORKING_DIRECTORY&gt; target property is set. The member will also be present in Visual Studio Generators &lt;#visual-studio-generators&gt; when <b>VS_DEBUGGER_WORKING_DIRECTORY</b> &lt;#prop_tgt:VS_DEBUGGER_WORKING_DIRECTORY&gt; is set. <p>This field was added in codemodel version 2.8.</p> </dd>
</dl>
<dl> 
<dt><b><b>dependencies</b></b></dt> 
<dd>Optional member that is present when the target depends on other targets. It is only present if the target is part of the build system. Imported targets are not part of the build system. Interface libraries are only part of the build system if they have sources or file sets. <p>The value is a JSON array of entries corresponding to the build dependencies. The array includes not just direct dependencies, but also transitive dependencies. All listed targets will build before this one.</p> <p>The list of dependencies reflects the <i>build graph</i> dependencies, not necessarily the link dependencies. If there are cycles in the link dependencies of static libraries, not all link dependencies will be reflected in this list of build graph dependencies.</p> <p>Each entry is a JSON object with members:</p> </dd>
</dl> <dl> 
<dt><b><b>id</b></b></dt> 
<dd>A string uniquely identifying the target on which this target depends. This matches the main <b>id</b> member of the other target.</dd> 
<dt><b><b>backtrace</b></b></dt> 
<dd>Optional member that is present when a CMake language backtrace to the <b>add_dependencies()</b> &lt;#command:add_dependencies&gt;, <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt;, or other command invocation that created this dependency is available. The value is an unsigned integer 0-based index into the <b>backtraceGraph</b> member's <b>nodes</b> array.</dd>
</dl>
<dl> 
<dt><b><b>linkLibraries</b></b></dt> 
<dd>Optional member that may be present when the target links directly to one or more other targets or libraries. It contains items that are used when linking this target. These come from the target's <b>LINK_LIBRARIES</b> &lt;#prop_tgt:LINK_LIBRARIES&gt; property (evaluated non-transitively), or the <b>INTERFACE_LINK_LIBRARIES_DIRECT</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES_DIRECT&gt; property of another target it links to directly or transitively. <p>Items that are only applied as usage requirements (such as being wrapped in a <b>$&lt;COMPILE_ONLY:...&gt;</b> &lt;#genex:COMPILE_ONLY&gt; expression) will not be present in this member.</p> <p>The value is a JSON array of entries. Each entry is a JSON object with members:</p> </dd>
</dl> <dl> 
<dt><b><b>id</b></b></dt> 
<dd>Optional member that is present when the library to be linked is a target. It uniquely identifies the target on which this one has a direct link relationship. This matches the main <b>id</b> member of that other target. <p>The target this <b>id</b> identifies is not necessarily part of the build system. It may be an imported target or an interface library with no sources or file sets.</p> <p>Exactly one of <b>id</b> or <b>fragment</b> will always be present.</p> </dd> 
<dt><b><b>fragment</b></b></dt> 
<dd>Optional member that is present when the library to be linked is not a target. It is a string containing the raw linker command line arguments that capture the relationship. These will typically be linking to libraries or frameworks by name rather than as a target. <p>Exactly one of <b>id</b> or <b>fragment</b> will always be present.</p> </dd> 
<dt><b><b>backtrace</b></b></dt> 
<dd>Optional member that is present when a CMake language backtrace to the command invocation that created this relationship is available. The value is an unsigned integer 0-based index into the <b>backtraceGraph</b> member's <b>nodes</b> array.</dd> 
<dt><b><b>fromDependency</b></b></dt> 
<dd>Optional member that is only present when the relationship is the result of an <b>INTERFACE_LINK_LIBRARIES_DIRECT</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES_DIRECT&gt; target property on one of this target's directly or transitively linked libraries. It is a JSON object with one member:</dd>
</dl> <dl> 
<dt><b><b>id</b></b></dt> 
<dd>A string uniquely identifying the target whose <b>INTERFACE_LINK_LIBRARIES_DIRECT</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES_DIRECT&gt; property created the relationship. The value matches the main <b>id</b> member of that target.</dd>
</dl>
<p>This field was added in codemodel version 2.9.</p>
<dl> 
<dt><b><b>interfaceLinkLibraries</b></b></dt> 
<dd>Optional member that may be present when the target has one or more interface link libraries. It contains items that are used when linking consumers of this target. These come from the target's <b>INTERFACE_LINK_LIBRARIES</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES&gt; property. <p>Items that are only applied as usage requirements (such as being wrapped in a <b>$&lt;COMPILE_ONLY:...&gt;</b> &lt;#genex:COMPILE_ONLY&gt; expression) will not be present in this member.</p> <p>The value is a JSON array of entries. Each entry is a JSON object with members:</p> </dd>
</dl> <dl> 
<dt><b><b>id</b></b></dt> 
<dd>Optional member that is present when the interface link library is for a target. It uniquely identifies that target, with the value matching the main <b>id</b> member of that target. <p>The target this <b>id</b> identifies is not necessarily part of the build system. It may be an imported target or an interface library with no sources or file sets.</p> <p>Exactly one of <b>id</b> or <b>fragment</b> will always be present.</p> </dd> 
<dt><b><b>fragment</b></b></dt> 
<dd>Optional member that is present when the interface link library is not for a target. It is a string containing the raw linker command line arguments to be applied to consumers of this target's interface link libraries. These will typically be linker arguments for linking to libraries or frameworks by name rather than as a target. <p>Exactly one of <b>id</b> or <b>fragment</b> will always be present.</p> </dd> 
<dt><b><b>backtrace</b></b></dt> 
<dd>Optional member that is present when a CMake language backtrace to the command invocation that created this interface relationship is available. The value is an unsigned integer 0-based index into the <b>backtraceGraph</b> member's <b>nodes</b> array.</dd>
</dl>
<p>This field was added in codemodel version 2.9.</p>
<dl> 
<dt><b><b>compileDependencies</b></b></dt> 
<dd>Optional member that may be present when the target links directly to one or more other targets that may provide usage requirements to this one. They affect how this target's sources are compiled. These relationships are defined by the target's <b>LINK_LIBRARIES</b> &lt;#prop_tgt:LINK_LIBRARIES&gt; property (evaluated non-transitively) and the <b>INTERFACE_LINK_LIBRARIES_DIRECT</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES_DIRECT&gt; property of other targets it links to directly or transitively. <p>Relationships that only apply linking requirements (such as being wrapped in a <b>$&lt;LINK_ONLY:...&gt;</b> &lt;#genex:LINK_ONLY&gt; expression) will not be present in this member.</p> <p>The value is a JSON array of entries. Each entry is a JSON object with members:</p> </dd>
</dl> <dl> 
<dt><b><b>id</b></b></dt> 
<dd>A string uniquely identifying the target on which this target directly depends. This matches the main <b>id</b> member of the other target. <p>The target this <b>id</b> identifies is not necessarily part of the build system. It may be an imported target or an interface library with no sources or file sets.</p> </dd> 
<dt><b><b>backtrace</b></b></dt> 
<dd>Optional member that is present when a CMake language backtrace to the command invocation that created this relationship is available. The value is an unsigned integer 0-based index into the <b>backtraceGraph</b> member's <b>nodes</b> array.</dd> 
<dt><b><b>fromDependency</b></b></dt> 
<dd>Optional member that is only present when the relationship is the result of an <b>INTERFACE_LINK_LIBRARIES_DIRECT</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES_DIRECT&gt; target property on one of this target's directly or transitively linked libraries. It is a JSON object with one member:</dd>
</dl> <dl> 
<dt><b><b>id</b></b></dt> 
<dd>A string uniquely identifying the target whose <b>INTERFACE_LINK_LIBRARIES_DIRECT</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES_DIRECT&gt; property created the relationship. The value matches the main <b>id</b> member of that target.</dd>
</dl>
<p>This field was added in codemodel version 2.9.</p>
<dl> 
<dt><b><b>interfaceCompileDependencies</b></b></dt> 
<dd>Optional member that may be present when the target has one or more interface linking relationships to other targets. It contains items that affect how consumers' sources are compiled. These relationships are defined by the target's <b>INTERFACE_LINK_LIBRARIES</b> &lt;#prop_tgt:INTERFACE_LINK_LIBRARIES&gt; property. <p>Relationships that only apply linking requirements (such as being wrapped in a <b>$&lt;LINK_ONLY:...&gt;</b> &lt;#genex:LINK_ONLY&gt; expression) will not be present in this member.</p> <p>The value is a JSON array of entries. Each entry is a JSON object with members:</p> </dd>
</dl> <dl> 
<dt><b><b>id</b></b></dt> 
<dd>A string uniquely identifying the target on which this target specifies an interface relationship. This matches the main <b>id</b> member of the other target. <p>The target this <b>id</b> identifies is not necessarily part of the build system. It may be an imported target or an interface library with no sources or file sets.</p> </dd> 
<dt><b><b>backtrace</b></b></dt> 
<dd>Optional member that is present when a CMake language backtrace to the command invocation that created this relationship is available. The value is an unsigned integer 0-based index into the <b>backtraceGraph</b> member's <b>nodes</b> array.</dd>
</dl>
<p>This field was added in codemodel version 2.9.</p>
<dl> 
<dt><b><b>objectDependencies</b></b></dt> 
<dd>Optional member that is present when the target has one or more entries in its <b>SOURCES</b> &lt;#prop_tgt:SOURCES&gt; property where the entry is specified using <b>$&lt;TARGET_OBJECTS:...&gt;</b> &lt;#genex:TARGET_OBJECTS&gt;, and where no other generator expression is used within the <b>$&lt;TARGET_OBJECTS:...&gt;</b> &lt;#genex:TARGET_OBJECTS&gt; expression. <p>The value is a JSON array of entries. Each entry is a JSON object with members:</p> </dd>
</dl> <dl> 
<dt><b><b>id</b></b></dt> 
<dd>A string uniquely identifying the target whose objects are referred to in the <b>$&lt;TARGET_OBJECTS:...&gt;</b> &lt;#genex:TARGET_OBJECTS&gt; expression. This matches the main <b>id</b> member of that other target.</dd> 
<dt><b><b>backtrace</b></b></dt> 
<dd>Optional member that is present when a CMake language backtrace to the command invocation that created this dependency is available. The value is an unsigned integer 0-based index into the <b>backtraceGraph</b> member's <b>nodes</b> array.</dd>
</dl>
<p>This field was added in codemodel version 2.9.</p>
<dl> 
<dt><b><b>orderDependencies</b></b></dt> 
<dd>Optional member that is present when the target has one or more direct order dependencies on other targets. Such dependencies may arise from calls to <b>add_dependencies()</b> &lt;#command:add_dependencies&gt; or from internal CMake processing. Unlike the <b>dependencies</b> array, the <b>ZERO_CHECK</b> target will not be included in <b>orderDependencies</b> (this is only relevant for <b>Xcode</b> &lt;#generator:Xcode&gt; and Visual Studio &lt;#visual-studio-generators&gt; generators). <p>The value is a JSON array of entries. Each entry is a JSON object with members:</p> </dd>
</dl> <dl> 
<dt><b><b>id</b></b></dt> 
<dd>A string uniquely identifying the target on which this target depends. This matches the main <b>id</b> member of the other target.</dd> 
<dt><b><b>backtrace</b></b></dt> 
<dd>Optional member that is present when a CMake language backtrace to the command invocation that created this dependency is available. The value is an unsigned integer 0-based index into the <b>backtraceGraph</b> member's <b>nodes</b> array.</dd>
</dl>
<p>This field was added in codemodel version 2.9.</p>
<dl> 
<dt><b><b>fileSets</b></b></dt> 
<dd>An optional member that is present when a target defines one or more file sets. The value is a JSON array of entries corresponding to the target's file sets. Each entry is a JSON object with members:</dd>
</dl> <dl> 
<dt><b><b>name</b></b></dt> 
<dd>A string specifying the name of the file set.</dd> 
<dt><b><b>type</b></b></dt> 
<dd>A string specifying the type of the file set. See <b>target_sources()</b> &lt;#command:target_sources&gt; supported file set types.</dd> 
<dt><b><b>visibility</b></b></dt> 
<dd>A string specifying the visibility of the file set; one of <b>PUBLIC</b>, <b>PRIVATE</b>, or <b>INTERFACE</b>.</dd> 
<dt><b><b>baseDirectories</b></b></dt> 
<dd>A JSON array of strings, each specifying a base directory containing sources in the file set. If the directory is inside the top-level source directory then the path is specified relative to that directory. Otherwise the path is absolute.</dd>
</dl>
<p>This field was added in codemodel version 2.5.</p>
<dl> 
<dt><b><b>sources</b></b></dt> 
<dd>A JSON array of entries corresponding to the target's source files. Each entry is a JSON object with members:</dd>
</dl> <dl> 
<dt><b><b>path</b></b></dt> 
<dd>A string specifying the path to the source file on disk, represented with forward slashes. If the file is inside the top-level source directory then the path is specified relative to that directory. Otherwise the path is absolute.</dd> 
<dt><b><b>compileGroupIndex</b></b></dt> 
<dd>Optional member that is present when the source is compiled. The value is an unsigned integer 0-based index into the <b>compileGroups</b> array.</dd> 
<dt><b><b>sourceGroupIndex</b></b></dt> 
<dd>Optional member that is present when the source is part of a source group either via the <b>source_group()</b> &lt;#command:source_group&gt; command or by default. The value is an unsigned integer 0-based index into the <b>sourceGroups</b> array.</dd> 
<dt><b><b>isGenerated</b></b></dt> 
<dd>Optional member that is present with boolean value <b>true</b> if the source is <b>GENERATED</b> &lt;#prop_sf:GENERATED&gt;.</dd> 
<dt><b><b>fileSetIndex</b></b></dt> 
<dd>Optional member that is present when the source is part of a file set. The value is an unsigned integer 0-based index into the <b>fileSets</b> array. <p>This field was added in codemodel version 2.5.</p> </dd> 
<dt><b><b>backtrace</b></b></dt> 
<dd>Optional member that is present when a CMake language backtrace to the <b>target_sources()</b> &lt;#command:target_sources&gt;, <b>add_executable()</b> &lt;#command:add_executable&gt;, <b>add_library()</b> &lt;#command:add_library&gt;, <b>add_custom_target()</b> &lt;#command:add_custom_target&gt;, or other command invocation that added this source to the target is available. The value is an unsigned integer 0-based index into the <b>backtraceGraph</b> member's <b>nodes</b> array.</dd>
</dl>
<dl> 
<dt><b><b>interfaceSources</b></b></dt> 
<dd>An optional member that is present when a target defines one or more interface sources. The value is a JSON array of entries corresponding to the target's interface source files. Each entry is a JSON object with members:</dd>
</dl> <dl> 
<dt><b><b>path</b></b></dt> 
<dd>A string specifying the path to the source file on disk, represented with forward slashes. If the file is inside the top-level source directory then the path is specified relative to that directory. Otherwise the path is absolute.</dd> 
<dt><b><b>sourceGroupIndex</b></b></dt> 
<dd>Optional member that is present when the source is part of a source group either via the <b>source_group()</b> &lt;#command:source_group&gt; command or by default. The value is an unsigned integer 0-based index into the <b>sourceGroups</b> array.</dd> 
<dt><b><b>isGenerated</b></b></dt> 
<dd>Optional member that is present with boolean value <b>true</b> if the source is <b>GENERATED</b> &lt;#prop_sf:GENERATED&gt;.</dd> 
<dt><b><b>fileSetIndex</b></b></dt> 
<dd>Optional member that is present when the source is part of a file set. The value is an unsigned integer 0-based index into the <b>fileSets</b> array.</dd>
</dl>
<p>This field was added in codemodel version 2.10.</p>
<dl> 
<dt><b><b>sourceGroups</b></b></dt> 
<dd>Optional member that is present when sources are grouped together by the <b>source_group()</b> &lt;#command:source_group&gt; command or by default. The value is a JSON array of entries corresponding to the groups. Each entry is a JSON object with members:</dd>
</dl> <dl> 
<dt><b><b>name</b></b></dt> 
<dd>A string specifying the name of the source group.</dd> 
<dt><b><b>sourceIndexes</b></b></dt> 
<dd>A JSON array listing the sources belonging to the group. Each entry is an unsigned integer 0-based index into the main <b>sources</b> array for the target.</dd> 
<dt><b><b>interfaceSourceIndexes</b></b></dt> 
<dd>Optional member that is present when at least one interface source file is part of the source group. The value is a JSON array listing the interface sources belonging to the group. Each entry is an unsigned integer 0-based index into the main <b>interfaceSources</b> array for the target. <p>This field was added in codemodel version 2.10.</p> </dd>
</dl>
<dl> 
<dt><b><b>compileGroups</b></b></dt> 
<dd>Optional member that is present when the target has sources that compile. The value is a JSON array of entries corresponding to groups of sources that all compile with the same settings. Each entry is a JSON object with members:</dd>
</dl> <dl> 
<dt><b><b>sourceIndexes</b></b></dt> 
<dd>A JSON array listing the sources belonging to the group. Each entry is an unsigned integer 0-based index into the main <b>sources</b> array for the target.</dd> 
<dt><b><b>language</b></b></dt> 
<dd>A string specifying the language (e.g. <b>C</b>, <b>CXX</b>, <b>Fortran</b>) of the toolchain is used to compile the source file.</dd> 
<dt><b><b>languageStandard</b></b></dt> 
<dd>Optional member that is present when the language standard is set explicitly (e.g. via <b>CXX_STANDARD</b> &lt;#prop_tgt:CXX_STANDARD&gt;) or implicitly by compile features. Each entry is a JSON object with two members:</dd>
</dl> <dl> 
<dt><b><b>backtraces</b></b></dt> 
<dd>Optional member that is present when a CMake language backtrace to the <b>&lt;LANG&gt;_STANDARD</b> setting is available. If the language standard was set implicitly by compile features those are used as the backtrace(s). It's possible for multiple compile features to require the same language standard so there could be multiple backtraces. The value is a JSON array with each entry being an unsigned integer 0-based index into the <b>backtraceGraph</b> member's <b>nodes</b> array.</dd> 
<dt><b><b>standard</b></b></dt> 
<dd>String representing the language standard.</dd>
</dl>
<p>This field was added in codemodel version 2.2.</p>
<dl> 
<dt><b><b>compileCommandFragments</b></b></dt> 
<dd>Optional member that is present when fragments of the compiler command line invocation are available. The value is a JSON array of entries specifying ordered fragments. Each entry is a JSON object with one member:</dd>
</dl> <dl> 
<dt><b><b>fragment</b></b></dt> 
<dd>A string specifying a fragment of the compile command line invocation. The value is encoded in the build system's native shell format.</dd> 
<dt><b><b>backtrace</b></b></dt> 
<dd>Optional member that is present when a CMake language backtrace to the command invocation that added this fragment is available. The value is an unsigned integer 0-based index into the <b>backtraceGraph</b> member's <b>nodes</b> array.</dd>
</dl>
<dl> 
<dt><b><b>includes</b></b></dt> 
<dd>Optional member that is present when there are include directories. The value is a JSON array with an entry for each directory. Each entry is a JSON object with members:</dd>
</dl> <dl> 
<dt><b><b>path</b></b></dt> 
<dd>A string specifying the path to the include directory, represented with forward slashes.</dd> 
<dt><b><b>isSystem</b></b></dt> 
<dd>Optional member that is present with boolean value <b>true</b> if the include directory is marked as a system include directory.</dd> 
<dt><b><b>backtrace</b></b></dt> 
<dd>Optional member that is present when a CMake language backtrace to the <b>target_include_directories()</b> &lt;#command:target_include_directories&gt; or other command invocation that added this include directory is available. The value is an unsigned integer 0-based index into the <b>backtraceGraph</b> member's <b>nodes</b> array.</dd>
</dl>
<dl> 
<dt><b><b>frameworks</b></b></dt> 
<dd>Optional member that is present when, on Apple platforms, there are frameworks. The value is a JSON array with an entry for each directory. Each entry is a JSON object with members:</dd>
</dl> <dl> 
<dt><b><b>path</b></b></dt> 
<dd>A string specifying the path to the framework directory, represented with forward slashes.</dd> 
<dt><b><b>isSystem</b></b></dt> 
<dd>Optional member that is present with boolean value <b>true</b> if the framework is marked as a system one.</dd> 
<dt><b><b>backtrace</b></b></dt> 
<dd>Optional member that is present when a CMake language backtrace to the <b>target_link_libraries()</b> &lt;#command:target_link_libraries&gt; or other command invocation that added this framework is available. The value is an unsigned integer 0-based index into the <b>backtraceGraph</b> member's <b>nodes</b> array.</dd>
</dl>
<p>This field was added in codemodel version 2.6.</p>
<dl> 
<dt><b><b>precompileHeaders</b></b></dt> 
<dd>Optional member that is present when <b>target_precompile_headers()</b> &lt;#command:target_precompile_headers&gt; or other command invocations set <b>PRECOMPILE_HEADERS</b> &lt;#prop_tgt:PRECOMPILE_HEADERS&gt; on the target. The value is a JSON array with an entry for each header. Each entry is a JSON object with members:</dd>
</dl> <dl> 
<dt><b><b>header</b></b></dt> 
<dd>Full path to the precompile header file.</dd> 
<dt><b><b>backtrace</b></b></dt> 
<dd>Optional member that is present when a CMake language backtrace to the <b>target_precompile_headers()</b> &lt;#command:target_precompile_headers&gt; or other command invocation that added this precompiled header is available. The value is an unsigned integer 0-based index into the <b>backtraceGraph</b> member's <b>nodes</b> array.</dd>
</dl>
<p>This field was added in codemodel version 2.1.</p>
<dl> 
<dt><b><b>defines</b></b></dt> 
<dd>Optional member that is present when there are preprocessor definitions. The value is a JSON array with an entry for each definition. Each entry is a JSON object with members:</dd>
</dl> <dl> 
<dt><b><b>define</b></b></dt> 
<dd>A string specifying the preprocessor definition in the format <b>&lt;name&gt;[=&lt;value&gt;]</b>, e.g. <b>DEF</b> or <b>DEF=1</b>.</dd> 
<dt><b><b>backtrace</b></b></dt> 
<dd>Optional member that is present when a CMake language backtrace to the <b>target_compile_definitions()</b> &lt;#command:target_compile_definitions&gt; or other command invocation that added this preprocessor definition is available. The value is an unsigned integer 0-based index into the <b>backtraceGraph</b> member's <b>nodes</b> array.</dd>
</dl>
<dl> 
<dt><b><b>sysroot</b></b></dt> 
<dd>Optional member that is present when the <b>CMAKE_SYSROOT_COMPILE</b> &lt;#variable:CMAKE_SYSROOT_COMPILE&gt; or <b>CMAKE_SYSROOT</b> &lt;#variable:CMAKE_SYSROOT&gt; variable is defined. The value is a JSON object with one member:</dd>
</dl> <dl> 
<dt><b><b>path</b></b></dt> 
<dd>A string specifying the absolute path to the sysroot, represented with forward slashes.</dd>
</dl>
<dl> 
<dt><b><b>backtraceGraph</b></b></dt> 
<dd>A &quot;codemodel&quot; version 2 &quot;backtrace graph&quot; whose nodes are referenced from <b>backtrace</b> members elsewhere in this &quot;target&quot; object.</dd>
</dl><h3>&quot;codemodel&quot; version 2 &quot;backtrace graph&quot;</h3>
<p>The <b>backtraceGraph</b> member of a &quot;codemodel&quot; version 2 &quot;directory&quot; object, or &quot;codemodel&quot; version 2 &quot;target&quot; object is a JSON object describing a graph of backtraces. Its nodes are referenced from <b>backtrace</b> members elsewhere in the containing object. The backtrace graph object members are:</p> <dl> 
<dt><b><b>nodes</b></b></dt> 
<dd>A JSON array listing nodes in the backtrace graph. Each entry is a JSON object with members:</dd>
</dl> <dl> 
<dt><b><b>file</b></b></dt> 
<dd>An unsigned integer 0-based index into the backtrace <b>files</b> array.</dd> 
<dt><b><b>line</b></b></dt> 
<dd>An optional member present when the node represents a line within the file. The value is an unsigned integer 1-based line number.</dd> 
<dt><b><b>command</b></b></dt> 
<dd>An optional member present when the node represents a command invocation within the file. The value is an unsigned integer 0-based index into the backtrace <b>commands</b> array.</dd> 
<dt><b><b>parent</b></b></dt> 
<dd>An optional member present when the node is not the bottom of the call stack. The value is an unsigned integer 0-based index of another entry in the backtrace <b>nodes</b> array.</dd>
</dl>
<dl> 
<dt><b><b>commands</b></b></dt> 
<dd>A JSON array listing command names referenced by backtrace nodes. Each entry is a string specifying a command name.</dd> 
<dt><b><b>files</b></b></dt> 
<dd>A JSON array listing CMake language files referenced by backtrace nodes. Each entry is a string specifying the path to a file, represented with forward slashes. If the file is inside the top-level source directory then the path is specified relative to that directory. Otherwise the path is absolute.</dd>
</dl><h3>Object Kind &quot;configureLog&quot;</h3>
<p>Added in version 3.26.</p>

<p>The <b>configureLog</b> object kind describes the location and contents of a <b>cmake-configure-log(7)</b> &lt;#manual:cmake-configure-log(7)&gt; file.</p>
<p>There is only one <b>configureLog</b> object major version, version 1.</p>
<p>Added in version 4.1: The <b>configureLog</b> object kind reply is described in machine-readable form by <b>this JSON schema</b>.</p>
 <h3>&quot;configureLog&quot; version 1</h3>
<p><b>configureLog</b> object version 1 is a JSON object:</p> 
<pre>{
  &quot;kind&quot;: &quot;configureLog&quot;,
  &quot;version&quot;: { &quot;major&quot;: 1, &quot;minor&quot;: 0 },
  &quot;path&quot;: &quot;/path/to/top-level-build-dir/CMakeFiles/CMakeConfigureLog.yaml&quot;,
  &quot;eventKindNames&quot;: [ &quot;try_compile-v1&quot;, &quot;try_run-v1&quot; ]
}
</pre>
<p>The members specific to <b>configureLog</b> objects are:</p> <dl> 
<dt><b><b>path</b></b></dt> 
<dd>A string specifying the path to the configure log file. Clients must read the log file from this path, which may be different than the path documented by <b>cmake-configure-log(7)</b> &lt;#manual:cmake-configure-log(7)&gt;. The log file may not exist if no events are logged.</dd> 
<dt><b><b>eventKindNames</b></b></dt> 
<dd>A JSON array whose entries are each a JSON string naming one of the <b>cmake-configure-log(7)</b> &lt;#manual:cmake-configure-log(7)&gt; versioned event kinds. At most one version of each configure log event kind will be listed. Although the configure log may contain other (versioned) event kinds, clients must ignore those that are not listed in this field.</dd>
</dl><h3>Object Kind &quot;cache&quot;</h3>
<p>The <b>cache</b> object kind lists cache entries. These are the Variables &lt;#cmake-language-variables&gt; stored in the persistent cache (<b>CMakeCache.txt</b>) for the build tree.</p>
<p>There is only one <b>cache</b> object major version, version 2. Version 1 does not exist to avoid confusion with that from <b><a href="/docs/linux/man/7-cmake-server/">cmake-server</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-server/">cmake-server</a>(7)&gt; mode.</p>
<p>Added in version 4.1: The <b>cache</b> object kind reply is described in machine-readable form by <b>this JSON schema</b>.</p>
 <h3>&quot;cache&quot; version 2</h3>
<p><b>cache</b> object version 2 is a JSON object:</p> 
<pre>{
  &quot;kind&quot;: &quot;cache&quot;,
  &quot;version&quot;: { &quot;major&quot;: 2, &quot;minor&quot;: 0 },
  &quot;entries&quot;: [
    {
      &quot;name&quot;: &quot;BUILD_SHARED_LIBS&quot;,
      &quot;value&quot;: &quot;ON&quot;,
      &quot;type&quot;: &quot;BOOL&quot;,
      &quot;properties&quot;: [
        {
          &quot;name&quot;: &quot;HELPSTRING&quot;,
          &quot;value&quot;: &quot;Build shared libraries&quot;
        }
      ]
    },
    {
      &quot;name&quot;: &quot;CMAKE_GENERATOR&quot;,
      &quot;value&quot;: &quot;Unix Makefiles&quot;,
      &quot;type&quot;: &quot;INTERNAL&quot;,
      &quot;properties&quot;: [
        {
          &quot;name&quot;: &quot;HELPSTRING&quot;,
          &quot;value&quot;: &quot;Name of generator.&quot;
        }
      ]
    }
  ]
}
</pre>
<p>The members specific to <b>cache</b> objects are:</p> <dl> 
<dt><b><b>entries</b></b></dt> 
<dd>A JSON array whose entries are each a JSON object specifying a cache entry. The members of each entry are:</dd>
</dl> <dl> 
<dt><b><b>name</b></b></dt> 
<dd>A string specifying the name of the entry.</dd> 
<dt><b><b>value</b></b></dt> 
<dd>A string specifying the value of the entry.</dd> 
<dt><b><b>type</b></b></dt> 
<dd>A string specifying the type of the entry used by <b><a href="/docs/linux/man/1-cmake-gui/">cmake-gui</a>(1)</b> &lt;#manual:<a href="/docs/linux/man/1-cmake-gui/">cmake-gui</a>(1)&gt; to choose a widget for editing.</dd> 
<dt><b><b>properties</b></b></dt> 
<dd>A JSON array of entries specifying associated cache entry properties &lt;#cache-entry-properties&gt;. Each entry is a JSON object containing members:</dd>
</dl> <dl> 
<dt><b><b>name</b></b></dt> 
<dd>A string specifying the name of the cache entry property.</dd> 
<dt><b><b>value</b></b></dt> 
<dd>A string specifying the value of the cache entry property.</dd>
</dl>
<h3>Object Kind &quot;cmakeFiles&quot;</h3>
<p>The <b>cmakeFiles</b> object kind lists files used by CMake while configuring and generating the build system. These include the <b>CMakeLists.txt</b> files as well as included <b>.cmake</b> files.</p>
<p>There is only one <b>cmakeFiles</b> object major version, version 1.</p>
<p>Added in version 4.1: The <b>cmakeFiles</b> object kind reply is described in machine-readable form by <b>this JSON schema</b>.</p>
 <h3>&quot;cmakeFiles&quot; version 1</h3>
<p><b>cmakeFiles</b> object version 1 is a JSON object:</p> 
<pre>{
  &quot;kind&quot;: &quot;cmakeFiles&quot;,
  &quot;version&quot;: { &quot;major&quot;: 1, &quot;minor&quot;: 1 },
  &quot;paths&quot;: {
    &quot;build&quot;: &quot;/path/to/top-level-build-dir&quot;,
    &quot;source&quot;: &quot;/path/to/top-level-source-dir&quot;
  },
  &quot;inputs&quot;: [
    {
      &quot;path&quot;: &quot;CMakeLists.txt&quot;
    },
    {
      &quot;isGenerated&quot;: true,
      &quot;path&quot;: &quot;/path/to/top-level-build-dir/.../CMakeSystem.cmake&quot;
    },
    {
      &quot;isExternal&quot;: true,
      &quot;path&quot;: &quot;/path/to/external/third-party/module.cmake&quot;
    },
    {
      &quot;isCMake&quot;: true,
      &quot;isExternal&quot;: true,
      &quot;path&quot;: &quot;/path/to/cmake/Modules/CMakeGenericSystem.cmake&quot;
    }
  ],
  &quot;globsDependent&quot;: [
    {
      &quot;expression&quot;: &quot;src/*.cxx&quot;,
      &quot;recurse&quot;: true,
      &quot;files&quot;: [
        &quot;src/foo.cxx&quot;,
        &quot;src/bar.cxx&quot;
      ]
    }
  ]
}
</pre>
<p>The members specific to <b>cmakeFiles</b> objects are:</p> <dl> 
<dt><b><b>paths</b></b></dt> 
<dd>A JSON object containing members:</dd>
</dl> <dl> 
<dt><b><b>source</b></b></dt> 
<dd>A string specifying the absolute path to the top-level source directory, represented with forward slashes.</dd> 
<dt><b><b>build</b></b></dt> 
<dd>A string specifying the absolute path to the top-level build directory, represented with forward slashes.</dd>
</dl>
<dl> 
<dt><b><b>inputs</b></b></dt> 
<dd>A JSON array whose entries are each a JSON object specifying an input file used by CMake when configuring and generating the build system. The members of each entry are:</dd>
</dl> <dl> 
<dt><b><b>path</b></b></dt> 
<dd>A string specifying the path to an input file to CMake, represented with forward slashes. If the file is inside the top-level source directory then the path is specified relative to that directory. Otherwise the path is absolute.</dd> 
<dt><b><b>isGenerated</b></b></dt> 
<dd>Optional member that is present with boolean value <b>true</b> if the path specifies a file that is under the top-level build directory and the build is out-of-source. This member is not available on in-source builds.</dd> 
<dt><b><b>isExternal</b></b></dt> 
<dd>Optional member that is present with boolean value <b>true</b> if the path specifies a file that is not under the top-level source or build directories.</dd> 
<dt><b><b>isCMake</b></b></dt> 
<dd>Optional member that is present with boolean value <b>true</b> if the path specifies a file in the CMake installation.</dd>
</dl>
<dl> 
<dt><b><b>globsDependent</b></b></dt> 
<dd>Optional member that is present when the project calls <b>file(GLOB)</b> &lt;#glob&gt; or <b>file(GLOB_RECURSE)</b> &lt;#glob-recurse&gt; with the <b>CONFIGURE_DEPENDS</b> option. The value is a JSON array of JSON objects, each specifying a globbing expression and the list of paths it matched. If the globbing expression no longer matches the same list of paths, CMake considers the build system to be out of date. <p>This field was added in <b>cmakeFiles</b> version 1.1.</p> <p>The members of each entry are:</p> </dd>
</dl> <dl> 
<dt><b><b>expression</b></b></dt> 
<dd>A string specifying the globbing expression.</dd> 
<dt><b><b>recurse</b></b></dt> 
<dd>Optional member that is present with boolean value <b>true</b> if the entry corresponds to a <b>file(GLOB_RECURSE)</b> &lt;#glob-recurse&gt; call. Otherwise the entry corresponds to a <b>file(GLOB)</b> &lt;#glob&gt; call.</dd> 
<dt><b><b>listDirectories</b></b></dt> 
<dd>Optional member that is present with boolean value <b>true</b> if <b>file(GLOB)</b> &lt;#glob&gt; was called without <b>LIST_DIRECTORIES false</b> or <b>file(GLOB_RECURSE)</b> &lt;#glob-recurse&gt; was called with <b>LIST_DIRECTORIES true</b>.</dd> 
<dt><b><b>followSymlinks</b></b></dt> 
<dd>Optional member that is present with boolean value <b>true</b> if <b>file(GLOB)</b> &lt;#glob&gt; was called with the <b>FOLLOW_SYMLINKS</b> option.</dd> 
<dt><b><b>relative</b></b></dt> 
<dd>Optional member that is present if <b>file(GLOB)</b> &lt;#glob&gt; was called with the <b>RELATIVE &lt;path&gt;</b> option. The value is a string containing the <b>&lt;path&gt;</b> given.</dd> 
<dt><b><b>paths</b></b></dt> 
<dd>A JSON array of strings specifying the paths matched by the call to <b>file(GLOB)</b> &lt;#glob&gt; or <b>file(GLOB_RECURSE)</b> &lt;#glob-recurse&gt;.</dd>
</dl>
<h3>Object Kind &quot;toolchains&quot;</h3>
<p>The <b>toolchains</b> object kind lists properties of the toolchains used during the build. These include the language, compiler path, ID, and version.</p>
<p>There is only one <b>toolchains</b> object major version, version 1.</p>
<p>Added in version 4.1: The <b>toolchains</b> object kind reply is described in machine-readable form by <b>this JSON schema</b>.</p>
 <h3>&quot;toolchains&quot; version 1</h3>
<p><b>toolchains</b> object version 1 is a JSON object:</p> 
<pre>{
  &quot;kind&quot;: &quot;toolchains&quot;,
  &quot;version&quot;: { &quot;major&quot;: 1, &quot;minor&quot;: 1 },
  &quot;toolchains&quot;: [
    {
      &quot;language&quot;: &quot;C&quot;,
      &quot;compiler&quot;: {
        &quot;path&quot;: &quot;/usr/bin/cc&quot;,
        &quot;commandFragment&quot;: &quot;--config x86_64-linux-gnu.cfg&quot;,
        &quot;id&quot;: &quot;GNU&quot;,
        &quot;version&quot;: &quot;9.3.0&quot;,
        &quot;implicit&quot;: {
          &quot;includeDirectories&quot;: [
            &quot;/usr/lib/gcc/x86_64-linux-gnu/9/include&quot;,
            &quot;/usr/local/include&quot;,
            &quot;/usr/include/x86_64-linux-gnu&quot;,
            &quot;/usr/include&quot;
          ],
          &quot;linkDirectories&quot;: [
            &quot;/usr/lib/gcc/x86_64-linux-gnu/9&quot;,
            &quot;/usr/lib/x86_64-linux-gnu&quot;,
            &quot;/usr/lib&quot;,
            &quot;/lib/x86_64-linux-gnu&quot;,
            &quot;/lib&quot;
          ],
          &quot;linkFrameworkDirectories&quot;: [],
          &quot;linkLibraries&quot;: [ &quot;gcc&quot;, &quot;gcc_s&quot;, &quot;c&quot;, &quot;gcc&quot;, &quot;gcc_s&quot; ]
        }
      },
      &quot;sourceFileExtensions&quot;: [ &quot;c&quot;, &quot;m&quot; ]
    },
    {
      &quot;language&quot;: &quot;CXX&quot;,
      &quot;compiler&quot;: {
        &quot;path&quot;: &quot;/usr/bin/c++&quot;,
        &quot;id&quot;: &quot;GNU&quot;,
        &quot;version&quot;: &quot;9.3.0&quot;,
        &quot;implicit&quot;: {
          &quot;includeDirectories&quot;: [
            &quot;/usr/include/c++/9&quot;,
            &quot;/usr/include/x86_64-linux-gnu/c++/9&quot;,
            &quot;/usr/include/c++/9/backward&quot;,
            &quot;/usr/lib/gcc/x86_64-linux-gnu/9/include&quot;,
            &quot;/usr/local/include&quot;,
            &quot;/usr/include/x86_64-linux-gnu&quot;,
            &quot;/usr/include&quot;
          ],
          &quot;linkDirectories&quot;: [
            &quot;/usr/lib/gcc/x86_64-linux-gnu/9&quot;,
            &quot;/usr/lib/x86_64-linux-gnu&quot;,
            &quot;/usr/lib&quot;,
            &quot;/lib/x86_64-linux-gnu&quot;,
            &quot;/lib&quot;
          ],
          &quot;linkFrameworkDirectories&quot;: [],
          &quot;linkLibraries&quot;: [
            &quot;stdc++&quot;, &quot;m&quot;, &quot;gcc_s&quot;, &quot;gcc&quot;, &quot;c&quot;, &quot;gcc_s&quot;, &quot;gcc&quot;
          ]
        }
      },
      &quot;sourceFileExtensions&quot;: [
        &quot;C&quot;, &quot;M&quot;, &quot;c++&quot;, &quot;cc&quot;, &quot;cpp&quot;, &quot;cxx&quot;, &quot;mm&quot;, &quot;CPP&quot;
      ]
    }
  ]
}
</pre>
<p>The members specific to <b>toolchains</b> objects are:</p> <dl> 
<dt><b><b>toolchains</b></b></dt> 
<dd>A JSON array whose entries are each a JSON object specifying a toolchain associated with a particular language. The members of each entry are:</dd>
</dl> <dl> 
<dt><b><b>language</b></b></dt> 
<dd>A JSON string specifying the toolchain language, like C or CXX. Language names are the same as language names that can be passed to the <b>project()</b> &lt;#command:project&gt; command. Because CMake only supports a single toolchain per language, this field can be used as a key.</dd> 
<dt><b><b>compiler</b></b></dt> 
<dd>A JSON object containing members:</dd>
</dl> <dl> 
<dt><b><b>path</b></b></dt> 
<dd>Optional member that is present when the <b>CMAKE_&lt;LANG&gt;_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER&gt; variable is defined for the current language. Its value is a JSON string holding the path to the compiler.</dd> 
<dt><b><b>commandFragment</b></b></dt> 
<dd>Optional member that is present when the <b>CMAKE_&lt;LANG&gt;_COMPILER</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER&gt; variable is a list containing multiple elements or the <b>CC</b> &lt;#envvar:CC&gt; or similar environment variable contains command line arguments after the compiler executable. Its value is a JSON string holding the second and further elements (mandatory arguments to the compiler) as a command line fragment. <p>This field was added in toolchains version 1.1.</p> </dd> 
<dt><b><b>id</b></b></dt> 
<dd>Optional member that is present when the <b>CMAKE_&lt;LANG&gt;_COMPILER_ID</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_ID&gt; variable is defined for the current language. Its value is a JSON string holding the ID (GNU, MSVC, etc.) of the compiler.</dd> 
<dt><b><b>version</b></b></dt> 
<dd>Optional member that is present when the <b>CMAKE_&lt;LANG&gt;_COMPILER_VERSION</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_VERSION&gt; variable is defined for the current language. Its value is a JSON string holding the version of the compiler.</dd> 
<dt><b><b>target</b></b></dt> 
<dd>Optional member that is present when the <b>CMAKE_&lt;LANG&gt;_COMPILER_TARGET</b> &lt;#variable:CMAKE_&lt;LANG&gt;_COMPILER_TARGET&gt; variable is defined for the current language. Its value is a JSON string holding the cross-compiling target of the compiler.</dd> 
<dt><b><b>implicit</b></b></dt> 
<dd>A JSON object containing members:</dd>
</dl> <dl> 
<dt><b><b>includeDirectories</b></b></dt> 
<dd>Optional member that is present when the <b>CMAKE_&lt;LANG&gt;_IMPLICIT_INCLUDE_DIRECTORIES</b> &lt;#variable:CMAKE_&lt;LANG&gt;_IMPLICIT_INCLUDE_DIRECTORIES&gt; variable is defined for the current language. Its value is a JSON array of JSON strings where each string holds a path to an implicit include directory for the compiler.</dd> 
<dt><b><b>linkDirectories</b></b></dt> 
<dd>Optional member that is present when the <b>CMAKE_&lt;LANG&gt;_IMPLICIT_LINK_DIRECTORIES</b> &lt;#variable:CMAKE_&lt;LANG&gt;_IMPLICIT_LINK_DIRECTORIES&gt; variable is defined for the current language. Its value is a JSON array of JSON strings where each string holds a path to an implicit link directory for the compiler.</dd> 
<dt><b><b>linkFrameworkDirectories</b></b></dt> 
<dd>Optional member that is present when the <b>CMAKE_&lt;LANG&gt;_IMPLICIT_LINK_FRAMEWORK_DIRECTORIES</b> &lt;#variable:CMAKE_&lt;LANG&gt;_IMPLICIT_LINK_FRAMEWORK_DIRECTORIES&gt; variable is defined for the current language. Its value is a JSON array of JSON strings where each string holds a path to an implicit link framework directory for the compiler.</dd> 
<dt><b><b>linkLibraries</b></b></dt> 
<dd>Optional member that is present when the <b>CMAKE_&lt;LANG&gt;_IMPLICIT_LINK_LIBRARIES</b> &lt;#variable:CMAKE_&lt;LANG&gt;_IMPLICIT_LINK_LIBRARIES&gt; variable is defined for the current language. Its value is a JSON array of JSON strings where each string holds a path to an implicit link library for the compiler.</dd>
</dl>
<dl> 
<dt><b><b>sourceFileExtensions</b></b></dt> 
<dd>Optional member that is present when the <b>CMAKE_&lt;LANG&gt;_SOURCE_FILE_EXTENSIONS</b> &lt;#variable:CMAKE_&lt;LANG&gt;_SOURCE_FILE_EXTENSIONS&gt; variable is defined for the current language. Its value is a JSON array of JSON strings where each string holds a file extension (without the leading dot) for the language.</dd>
</dl>
<h2>Copyright</h2>
<p>2000-2026 Kitware, Inc. and Contributors</p>
