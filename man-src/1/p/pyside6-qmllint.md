---
title: "pyside6-qmllint(1)"
name: "pyside6-qmllint"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyside6-qmllint/"
description: "pyside6-qmllint – qmllint"
---

<p>pyside6-qmllint – qmllint</p> <h2>SYNOPSIS</h2>
<pre><code>qmllint [options] files</code></pre><h2>DESCRIPTION</h2>
<p>QML syntax verifier and analyzer</p> <h3>All warnings can be set to three levels:</h3>
<dl> 
 
<dd>disable - Fully disables the warning. info - Displays the warning but does not influence the return code. warning - Displays the warning and leads to a non-zero exit code if more warnings than max-warnings occur. error - Displays the warning as error and leads to a non-zero exit code if encountered.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays help on commandline options.</dd> 
<dt><b>--help-all</b></dt> 
<dd>Displays help, including generic Qt options.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Displays version information.</dd> 
<dt><b>-s</b>, <b>--silent</b></dt> 
<dd>Don't output syntax errors</dd> 
<dt><b>--json</b> &lt;file&gt;</dt> 
<dd>Write output as JSON to file (or use the special filename '-' to write to stdout)</dd> 
<dt><b>--write-defaults</b></dt> 
<dd>Writes defaults settings to .qmllint.ini and exits (Warning: This will overwrite any existing settings and comments!)</dd> 
<dt><b>--ignore-settings</b></dt> 
<dd>Ignores all settings files and only takes command line options into consideration</dd> 
<dt><b>-M</b>, <b>--module</b></dt> 
<dd>Lint modules instead of files</dd> 
<dt><b>--resource</b> &lt;resource&gt;</dt> 
<dd>Look for related files in the given resource file</dd> 
<dt><b>-I</b>, <b>--qmldirs</b> &lt;directory&gt;</dt> 
<dd>Look for QML modules in specified directory</dd> 
<dt><b>-E</b></dt> 
<dd>Use the QML_IMPORT_PATH environment variable to look for QML Modules</dd> 
<dt><b>--bare</b></dt> 
<dd>Do not include default import directories or the current directory. This may be used to run qmllint on a project using a different Qt version.</dd> 
<dt><b>-i</b>, <b>--qmltypes</b> &lt;qmldirs&gt;</dt> 
<dd>Import the specified qmldir files. By default, the qmldir file found in the current directory is used if present. If no qmldir file is found,but qmltypes files are, those are imported instead. When this option is set, you have to explicitly add the qmldir or any qmltypes files in the current directory if you want it to be used. Importing qmltypes files without their corresponding qmldir file is inadvisable.</dd> 
<dt><b>-f</b>, <b>--fix</b></dt> 
<dd>Automatically apply fix suggestions</dd> 
<dt><b>--dry-run</b></dt> 
<dd>Only print out the contents of the file after fix suggestions without applying them. Also prints the settings file that would be used for this instance.</dd> 
<dt><b>--list-plugins</b></dt> 
<dd>List all available plugins</dd> 
<dt><b>-D</b>, <b>--disable-plugins</b> &lt;plugins&gt;</dt> 
<dd>List of qmllint plugins to disable (all to disable all plugins)</dd> 
<dt><b>-P</b>, <b>--plugin-paths</b> &lt;directory&gt;</dt> 
<dd>Look for qmllint plugins in specified directory</dd> 
<dt><b>-W</b>, <b>--max-warnings</b> &lt;count&gt;</dt> 
<dd>Exit with an error code if more than &quot;count&quot; manywarnings are found by qmllint. By default or if &quot;count&quot; is <b>-1</b>, warnings do not cause qmllint to return with an error exit code.</dd> 
<dt><b>--access-singleton-via-object</b> &lt;level&gt;</dt> 
<dd>Warn if a singleton is accessed via an object (default: warning)</dd> 
<dt><b>--alias-cycle</b> &lt;level&gt;</dt> 
<dd>Warn about alias cycles (default: warning)</dd> 
<dt><b>--assignment-in-condition</b> &lt;level&gt;</dt> 
<dd>Warn about using assignment in conditions. (default: warning)</dd> 
<dt><b>--comma</b> &lt;level&gt;</dt> 
<dd>Warn about using comma expressions. (default: warning)</dd> 
<dt><b>--component-children-count</b> &lt;level&gt;</dt> 
<dd>Warn about Components that don't have exactly one child (default: warning)</dd> 
<dt><b>--confusing-expression-statement</b> &lt;level&gt;</dt> 
<dd>Warn about expression statement that has no obvious effect. (default: warning)</dd> 
<dt><b>--confusing-minuses</b> &lt;level&gt;</dt> 
<dd>Warn about confusing minuses. (default: warning)</dd> 
<dt><b>--confusing-pluses</b> &lt;level&gt;</dt> 
<dd>Warn about confusing pluses. (default: warning)</dd> 
<dt><b>--context-properties</b> &lt;level&gt;</dt> 
<dd>Warn about using context properties. (default: warning)</dd> 
<dt><b>--enums-are-not-types</b> &lt;level&gt;</dt> 
<dd>Warn about the use of enumerations as types. (default: warning)</dd> 
<dt><b>--equality-type-coercion</b> &lt;level&gt;</dt> 
<dd>Warn about coercions due to usages of '==' and '!=' (default: warning)</dd> 
<dt><b>--deprecated</b> &lt;level&gt;</dt> 
<dd>Warn about deprecated properties and types (default: warning)</dd> 
<dt><b>--duplicate-enum-entries</b> &lt;level&gt;</dt> 
<dd>Warn about duplicate enum entries (default: warning)</dd> 
<dt><b>--duplicate-import</b> &lt;level&gt;</dt> 
<dd>Warn about duplicate imports (default: warning)</dd> 
<dt><b>--duplicate-inline-component</b> &lt;level&gt;</dt> 
<dd>Warn about duplicate inline components (default: warning)</dd> 
<dt><b>--duplicate-property-binding</b> &lt;level&gt;</dt> 
<dd>Warn about duplicate property bindings (default: warning)</dd> 
<dt><b>--duplicated-name</b> &lt;level&gt;</dt> 
<dd>Warn about duplicated property/signal names (default: warning)</dd> 
<dt><b>--enum-entry-matches-enum</b> &lt;level&gt;</dt> 
<dd>Warn about enum entries named the same as the enum itself (default: warning)</dd> 
<dt><b>--eval</b> &lt;level&gt;</dt> 
<dd>Warn about uses of eval() (default: warning)</dd> 
<dt><b>--import</b> &lt;level&gt;</dt> 
<dd>Warn about failing imports and deprecated qmltypes (default: warning)</dd> 
<dt><b>--incompatible-type</b> &lt;level&gt;</dt> 
<dd>Warn about incompatible types (default: warning)</dd> 
<dt><b>--inheritance-cycle</b> &lt;level&gt;</dt> 
<dd>Warn about inheritance cycles (default: warning)</dd> 
<dt><b>--invalid-lint-directive</b> &lt;level&gt;</dt> 
<dd>Warn if an invalid qmllint comment is found (default: warning)</dd> 
<dt><b>--literal-constructor</b> &lt;level&gt;</dt> 
<dd>Warn about using literal constructors, like Boolean or String for example. (default: warning)</dd> 
<dt><b>--missing-enum-entry</b> &lt;level&gt;</dt> 
<dd>Warn about using missing enum values. (default: warning)</dd> 
<dt><b>--missing-property</b> &lt;level&gt;</dt> 
<dd>Warn about missing properties (default: warning)</dd> 
<dt><b>--missing-type</b> &lt;level&gt;</dt> 
<dd>Warn about missing types (default: warning)</dd> 
<dt><b>--multiline-strings</b> &lt;level&gt;</dt> 
<dd>Warn about multiline strings (default: info)</dd> 
<dt><b>--non-list-property</b> &lt;level&gt;</dt> 
<dd>Warn about non-list properties (default: warning)</dd> 
<dt><b>--non-root-enum</b> &lt;level&gt;</dt> 
<dd>Warn about enums defined outside the root component (default: warning)</dd> 
<dt><b>--property-override</b> &lt;level&gt;</dt> 
<dd>Warn about wrongly overriding properties from a base class (default: warning)</dd> 
<dt><b>--unterminated-case</b> &lt;level&gt;</dt> 
<dd>Warn about non-empty case blocks that are not terminated by control flow or by a fallthrough comment (default: warning)</dd> 
<dt><b>--prefer-non-var-properties</b> &lt;level&gt;</dt> 
<dd>Warn about var properties that could use a more specific type (default: warning)</dd> 
<dt><b>--prefixed-import-type</b> &lt;level&gt;</dt> 
<dd>Warn about prefixed import types (default: warning)</dd> 
<dt><b>--read-only-property</b> &lt;level&gt;</dt> 
<dd>Warn about writing to read-only properties (default: warning)</dd> 
<dt><b>--redundant-optional-chaining</b> &lt;level&gt;</dt> 
<dd>Warn about optional chaining on non-voidable and non-nullable base (default: warning)</dd> 
<dt><b>--required</b> &lt;level&gt;</dt> 
<dd>Warn about required properties (default: warning)</dd> 
<dt><b>--signal-handler-parameters</b> &lt;level&gt;</dt> 
<dd>Warn about bad signal handler parameters (default: warning)</dd> 
<dt><b>--stale-property-read</b> &lt;level&gt;</dt> 
<dd>Warn about bindings reading non-constant and non-notifiable properties (default: warning)</dd> 
<dt><b>--top-level-component</b> &lt;level&gt;</dt> 
<dd>Warn if a top level Component is encountered (default: warning)</dd> 
<dt><b>--translation-function-mismatch</b> &lt;level&gt;</dt> 
<dd>Warn about usages of ID and non-ID translation functions in the same file. (default: warning)</dd> 
<dt><b>--uncreatable-type</b> &lt;level&gt;</dt> 
<dd>Warn if uncreatable types are created (default: warning)</dd> 
<dt><b>--unintentional-empty-block</b> &lt;level&gt;</dt> 
<dd>Warn about bindings that contain only an empty block (default: warning)</dd> 
<dt><b>--unqualified</b> &lt;level&gt;</dt> 
<dd>Warn about unqualified identifiers and how to fix them (default: warning)</dd> 
<dt><b>--unreachable-code</b> &lt;level&gt;</dt> 
<dd>Warn about unreachable code. (default: warning)</dd> 
<dt><b>--unresolved-alias</b> &lt;level&gt;</dt> 
<dd>Warn about unresolved aliases (default: warning)</dd> 
<dt><b>--unresolved-type</b> &lt;level&gt;</dt> 
<dd>Warn about unresolved types (default: warning)</dd> 
<dt><b>--unused-imports</b> &lt;level&gt;</dt> 
<dd>Warn about unused imports (default: info)</dd> 
<dt><b>--var-used-before-declaration</b> &lt;level&gt;</dt> 
<dd>Warn if a variable is used before declaration (default: warning)</dd> 
<dt><b>--with</b> &lt;level&gt;</dt> 
<dd>Warn about with statements as they can cause false positives when checking for unqualified access (default: warning)</dd>
</dl>
<p><b>--QtDesignStudio</b>.FunctionsNotSupportedInQmlUi &lt;lev Warn about unsupported</p>
<dl> 
<dt>el&gt;</dt> 
<dd>function calls in ui.qml files (default: warning)</dd>
</dl>
<p><b>--QtDesignStudio</b>.ReferenceToParentItemNotSupported Warn about references to</p>
<dl> 
<dt>ByVisualDesigner &lt;level&gt;</dt> 
<dd>the parent of a root Component in ui.qml files (default: warning)</dd>
</dl>
<p><b>--QtDesignStudio</b>.ImperativeCodeNotEditableInVisual Warn about unwanted</p>
<dl> 
<dt>Designer &lt;level&gt;</dt> 
<dd>assignments ui.qml files (default: warning)</dd> 
<dt><b>--QtDesignStudio</b>.UnsupportedTypeInQmlUi &lt;level&gt;</dt> 
<dd>Warn about unsupported types in ui.qml files (default: warning)</dd>
</dl>
<p><b>--QtDesignStudio</b>.InvalidIdeInVisualDesigner &lt;level Warn about ambiguous id</p>
<dl> 
<dt>&gt;</dt> 
<dd>names in ui.qml files (default: warning)</dd>
</dl>
<p><b>--QtDesignStudio</b>.UnsupportedRootTypeInQmlUi &lt;level Warn about unsupported</p>
<dl> 
<dt>&gt;</dt> 
<dd>root types in ui.qml files (default: warning)</dd> 
<dt><b>--Quick</b>.layout-positioning &lt;level&gt;</dt> 
<dd>Warn about using the wrong kind of positioning in layouts (default: warning)</dd> 
<dt><b>--Quick</b>.attached-property-type &lt;level&gt;</dt> 
<dd>Warn about attached properties being used in the wrong type (default: warning)</dd> 
<dt><b>--Quick</b>.anchor-combinations &lt;level&gt;</dt> 
<dd>Warn about invalid anchor combinations (default: warning)</dd> 
<dt><b>--Quick</b>.controls-native-customize &lt;level&gt;</dt> 
<dd>Warn about unsupported customizing of native controls (default: warning)</dd> 
<dt><b>--Quick</b>.unexpected-var-type &lt;level&gt;</dt> 
<dd>Warn about incompatible types being set on var properties (default: warning)</dd> 
<dt><b>--Quick</b>.property-changes-parsed &lt;level&gt;</dt> 
<dd>Warn about legacy PropertyChanges that rely on the custom parser (default: warning)</dd> 
<dt><b>--Quick</b>.color &lt;level&gt;</dt> 
<dd>Warn about invalid color values. (default: warning)</dd> 
<dt><b>--Quick</b>.state-no-child-item &lt;level&gt;</dt> 
<dd>Warn about State Objects that have illegal child items (default: warning)</dd>
</dl> <h3>Arguments:</h3>
<dl> 
<dt>files</dt> 
<dd>list of qml or js files to verify</dd>
</dl>
