---
title: "r_esil(3)"
name: "r_esil"
section: "3"
letter: "r"
url: "/docs/linux/man/3-r_esil/"
description: "r_esil – radare2 ESIL (Evaluable Strings Intermediate Language) library"
---

<p><code>r_esil</code> – radare2 ESIL (Evaluable Strings Intermediate Language) library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;r_esil.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <code>r_esil</code> library implements ESIL, a stack-based intermediate language for symbolic execution and emulation in radare2. ESIL allows for architecture-independent representation of CPU instructions, enabling analysis, emulation, and symbolic computation across different architectures.</p>
<p>The core structure is <var>REsil</var>, which maintains a stack, registers, memory interfaces, and operation handlers for executing ESIL expressions.</p> <h2>INITIALIZATION</h2>
<p>Create and configure ESIL contexts and their runtime dependencies so they are ready for parsing, execution and interaction with radare2 analysis and I/O layers.</p>
<p><var>REsilOptions</var> <code>r_esil_options</code>(<var>void *reg</var>, <var>void *iob</var>)</p>
<p>Returns a stack-allocated REsilOptions struct prefilled with sane defaults (stacksize 4096, no iotrap, 64bit addresses). When reg and/or iob are passed they bind the simple register (RReg) and memory (RIOBind) interfaces; pass NULL,NULL for an anal-backed or standalone instance whose interfaces are wired later by r_esil_setup. Tweak the returned struct's fields before handing it to a constructor.</p>
<p><var>REsil *</var> <code>r_esil_new</code>(<var>REsilOptions *opt</var>)</p>
<p>Allocates and initializes a new ESIL instance from the given options (or built-in defaults when opt is NULL).</p>
<p><var>bool</var> <code>r_esil_init</code>(<var>REsil *esil</var>, <var>REsilOptions *opt</var>)</p>
<p>Initializes a caller-owned ESIL structure in place from the given options. Any interface that has a user pointer but no callbacks is filled with the default implementations.</p>
<p><var>void</var> <code>r_esil_free</code>(<var>REsil *esil</var>)</p>
<p>Frees all resources associated with the ESIL instance.</p> <h2>PARSING AND EXECUTION</h2>
<p>Convert ESIL strings into runtime operations and drive the ESIL virtual machine to evaluate or emulate instruction semantics; these routines are the entry points for feeding ESIL expressions into the engine.</p>
<p><var>bool</var> <code>r_esil_parse</code>(<var>REsil *esil</var>, <var>const char *str</var>)</p>
<p>Parses and executes an ESIL expression string.</p>
<p><var>bool</var> <code>r_esil_runword</code>(<var>REsil *esil</var>, <var>RStrs word</var>)</p>
<p>Executes a single ESIL operation word given as a slice. Wrap a NUL-terminated C string with <code>r_strs_from</code>() (or <code>R_STRS_LIT</code>() for literals) to run it.</p> <h2>STACK OPERATIONS</h2>
<p>Manipulate the ESIL evaluation stack directly when constructing or inspecting temporary values used during expression evaluation.</p>
<p><var>bool</var> <code>r_esil_push</code>(<var>REsil *esil</var>, <var>RStrs s</var>)</p>
<p>Pushes a value or expression onto the ESIL stack as a slice. Wrap a NUL-terminated C string with <code>r_strs_from</code>() (or <code>R_STRS_LIT</code>() for literals) to push it.</p>
<p><var>RStrs</var> <code>r_esil_pop</code>(<var>REsil *esil</var>)</p>
<p>Pops the top value from the ESIL stack as a slice.</p>
<p><var>bool</var> <code>r_esil_pushnum</code>(<var>REsil *esil</var>, <var>ut64 num</var>)</p>
<p>Pushes a numeric value onto the stack.</p> <h2>REGISTER ACCESS</h2>
<p>Query and modify the register state the ESIL engine uses; these functions bridge ESIL and the radare2 register model (RReg) and are used extensively by core components to read/write CPU state silently or with callbacks.</p>
<p><var>bool</var> <code>r_esil_reg_read</code>(<var>REsil *esil</var>, <var>const char *regname</var>, <var>ut64 *val</var>, <var>ut32 *size</var>)</p>
<p>Reads the value of a register.</p>
<p><var>bool</var> <code>r_esil_reg_write</code>(<var>REsil *esil</var>, <var>const char *name</var>, <var>ut64 val</var>)</p>
<p>Writes a value to a register.</p> <h2>MEMORY ACCESS</h2>
<p>Read from and write into the memory backing used by ESIL. Implementations may use the radare2 I/O bindings so ESIL memory operations map to the analyzed process or file backend.</p>
<p><var>bool</var> <code>r_esil_mem_read</code>(<var>REsil *esil</var>, <var>ut64 addr</var>, <var>ut8 *buf</var>, <var>int len</var>)</p>
<p>Reads memory at the specified address.</p>
<p><var>bool</var> <code>r_esil_mem_write</code>(<var>REsil *esil</var>, <var>ut64 addr</var>, <var>const ut8 *buf</var>, <var>int len</var>)</p>
<p>Writes data to memory at the specified address.</p> <h2>OPERATIONS</h2>
<p>Register, query or remove ESIL operation handlers. Custom operations can be installed to extend or override built-in ESIL semantics at runtime.</p>
<p><var>bool</var> <code>r_esil_set_op</code>(<var>REsil *esil</var>, <var>const char *op</var>, <var>REsilOpCb code</var>, <var>ut32 push</var>, <var>ut32 pop</var>, <var>ut32 type</var>, <var>const char *info</var>)</p>
<p>Defines a custom ESIL operation.</p>
<p><var>REsilOp *</var> <code>r_esil_get_op</code>(<var>REsil *esil</var>, <var>RStrs w</var>)</p>
<p>Retrieves information about an ESIL operation by slice. Wrap a NUL-terminated C string with <code>r_strs_from</code>() (or <code>R_STRS_LIT</code>() for literals) to look it up.</p> <h2>PLUGINS</h2>
<p>Manage architecture or feature plugins which provide arch-specific ESIL initialization, helpers and extra op handlers; activating a plugin hooks it into the ESIL instance used by analysis and emulation.</p>
<p><var>bool</var> <code>r_esil_plugin_add</code>(<var>REsil *esil</var>, <var>REsilPlugin *plugin</var>)</p>
<p>Adds an ESIL plugin for architecture-specific operations.</p>
<p><var>bool</var> <code>r_esil_plugin_activate</code>(<var>REsil *esil</var>, <var>const char *name</var>)</p>
<p>Activates an ESIL plugin by name.</p> <h2>TRACING</h2>
<p>Record and inspect execution traces produced while ESIL evaluates expressions. The trace subsystem captures ops, memory and register accesses to aid analysis and debugging of emulation sessions.</p>
<p><var>REsilTrace *</var> <code>r_esil_trace_new</code>(<var>REsil *esil</var>)</p>
<p>Creates a new trace for recording ESIL execution.</p>
<p><var>void</var> <code>r_esil_trace_op</code>(<var>REsil *esil</var>, <var>struct r_anal_op_t *op</var>)</p>
<p>Traces the execution of an analysis operation.</p> <h2>INTERRUPTS AND SYSCALLS</h2>
<p>Install handlers or trigger software interrupts and syscalls from ESIL; these hooks allow embedding environment-specific behavior (e.g. syscalls emulation) into ESIL evaluation.</p>
<p><var>bool</var> <code>r_esil_set_interrupt</code>(<var>REsil *esil</var>, <var>ut32 intr_num</var>, <var>REsilHandlerCB cb</var>, <var>void *user</var>)</p>
<p>Sets a handler for a specific interrupt number.</p>
<p><var>bool</var> <code>r_esil_set_syscall</code>(<var>REsil *esil</var>, <var>ut32 sysc_num</var>, <var>REsilHandlerCB cb</var>, <var>void *user</var>)</p>
<p>Sets a handler for a specific syscall number.</p> <h2>COMPILER</h2>
<p>Provide utilities to translate or compile ESIL expressions into other forms such as C-like code (esil-&gt;c) and to reuse ESIL parsing logic outside a running engine.</p>
<p><var>REsilCompiler *</var> <code>r_esil_compiler_new</code>(<var>void</var>)</p>
<p>Creates a new ESIL compiler for converting expressions.</p>
<p><var>bool</var> <code>r_esil_compiler_parse</code>(<var>REsilCompiler *ec</var>, <var>const char *expr</var>)</p>
<p>Parses an ESIL expression into the compiler.</p> <h2>EXAMPLES</h2>
<p>Show how to wire ESIL to minimal register and memory callbacks to evaluate an expression and retrieve the result, plus a compact low-level example that demonstrates direct stack manipulation and simple expression-level debugging.</p>
<p>Full example: set up register and memory callbacks, evaluate an ESIL string, and read the result:</p> <pre>/* Simple register callbacks that only handle &quot;rax&quot; and &quot;rbx&quot; for demo */
static bool my_is_reg(void *user, const char *name) {
    return !strcmp(name, &quot;rax&quot;) || !strcmp(name, &quot;rbx&quot;);
}
static bool my_reg_read(void *user, const char *name, ut64 *res) {
    if (!strcmp(name, &quot;rax&quot;)) { *res = 0x10; return true; }
    if (!strcmp(name, &quot;rbx&quot;)) { *res = 0x20; return true; }
    return false;
}
static bool my_reg_write(void *user, const char *name, ut64 val) {
    /* store val into your backend */
    (void)user; (void)name; (void)val; return true;
}
static ut32 my_reg_size(void *user, const char *name) { (void)user; (void)name; return 64; }

/* Simple memory callbacks using a flat buffer */
static ut8 my_mem[0x10000];
static bool my_mem_read(void *user, ut64 addr, ut8 *buf, int len) {
    memcpy (buf, my_mem + addr, len); return true;
}
static bool my_mem_write(void *user, ut64 addr, const ut8 *buf, int len) {
    memcpy (my_mem + addr, buf, len); return true;
}

int main(void) {
    REsilRegInterface reg_if = { .reg = NULL, .is_reg = my_is_reg, .reg_read = my_reg_read, .reg_write = my_reg_write, .reg_size = my_reg_size };
    REsilMemInterface mem_if = { .mem = NULL, .mem_read = my_mem_read, .mem_write = my_mem_write };

    REsilOptions opt = r_esil_options (NULL, NULL);
    opt.stacksize = 128;
    opt.ifaces.reg = reg_if;
    opt.ifaces.mem = mem_if;
    REsil *esil = r_esil_new (&amp;opt);
    if (!esil) return -1;

    // Evaluate an expression that reads RAX, adds 8 and leaves the result on the stack
    r_esil_parse (esil, &quot;rax,8,+&quot;);

    // Pop the result as a slice (arena-backed, no free needed)
    RStrs res = r_esil_pop (esil);
    if (!r_strs_empty (res)) {
        printf (&quot;esil result: %s0, res.a);
    }

    r_esil_free (esil);
    return 0;
}</pre> <p>Low-level example: push/pop and expression-level debugging similar to the esil debugger (show stack, run a single operation):</p> <pre>REsilOptions opt = r_esil_options (NULL, NULL);
opt.stacksize = 32;
REsil *esil = r_esil_new (&amp;opt);
// push two numbers, run the '+' op and inspect the result
r_esil_pushnum (esil, 2);
r_esil_pushnum (esil, 3);
// run the '+' word directly (same as parsing &quot;2,3,+&quot;)
r_esil_runword (esil, R_STRS_LIT (&quot;+&quot;));
RStrs sum = r_esil_pop (esil);
printf (&quot;2 + 3 = %s0, sum.a);

// dump stack state (useful when interactively debugging expressions)
r_esil_dumpstack (esil);

r_esil_free (esil);</pre> <h2>SEE ALSO</h2>
<p>r_anal(3), r_reg(3), r_io(3)</p>
