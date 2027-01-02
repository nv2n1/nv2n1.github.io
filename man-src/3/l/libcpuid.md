---
title: "libcpuid(3)"
name: "libcpuid"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libcpuid/"
description: "libcpuid – LibCPUID"
---

<p>libcpuid – LibCPUID</p>
<p> <br/> - LibCPUID provides CPU identification.</p>
 <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct cpu_raw_data_t Contains just the raw CPUID data. struct cpu_raw_data_array_t Contains an array of raw CPUID data. struct cpu_sgx_t This contains information about SGX features of the processor Example usage: struct x86_id_t Contains x86 specific info. struct arm_id_t Contains ARM specific info. struct cpu_id_t This contains the recognized CPU features/info. struct system_id_t This contains the recognized features/info for all CPUs on the system. struct cpu_mark_t Internal structure, used in cpu_tsc_mark, cpu_tsc_unmark and cpu_clock_by_mark. struct cpu_epc_t The return value of cpuid_get_epc(). struct cpu_list_t a structure that holds a list of processor names</p><h3>Macros</h3><pre><code>#define LIBCPUID_DEPRECATED(message)
#define NUM_CPU_VENDORS NUM_CPU_VENDORS
#define NUM_CPU_ARCHITECTURES NUM_CPU_ARCHITECTURES
#define NUM_FEATURE_LEVELS NUM_FEATURE_LEVELS
#define NUM_CPU_PURPOSES NUM_CPU_PURPOSES
#define NUM_HYPERVISOR_VENDORS NUM_HYPERVISOR_VENDORS
#define CPU_INVALID_VALUE 0x3fffffff</code></pre><h3>Typedefs</h3><pre><code>typedef void(* libcpuid_warn_fn_t) (const char *msg)</code></pre><h3>Enumerations</h3><p>enum cpu_vendor_t { VENDOR_INTEL = 0, VENDOR_AMD, VENDOR_CYRIX, VENDOR_NEXGEN, VENDOR_TRANSMETA, VENDOR_UMC, VENDOR_CENTAUR, VENDOR_RISE, VENDOR_SIS, VENDOR_NSC, VENDOR_HYGON, VENDOR_ARM, VENDOR_BROADCOM, VENDOR_CAVIUM, VENDOR_DEC, VENDOR_FUJITSU, VENDOR_HISILICON, VENDOR_INFINEON, VENDOR_FREESCALE, VENDOR_NVIDIA, VENDOR_APM, VENDOR_QUALCOMM, VENDOR_SAMSUNG, VENDOR_MARVELL, VENDOR_APPLE, VENDOR_FARADAY, VENDOR_MICROSOFT, VENDOR_PHYTIUM, VENDOR_AMPERE, NUM_CPU_VENDORS, VENDOR_UNKNOWN = -1 } CPU vendor, as guessed from the Vendor String. enum cpu_architecture_t { ARCHITECTURE_X86 = 0, ARCHITECTURE_ARM, NUM_CPU_ARCHITECTURES, ARCHITECTURE_UNKNOWN = -1 } CPU architecture. enum cpu_feature_level_t { FEATURE_LEVEL_I386, FEATURE_LEVEL_I486, FEATURE_LEVEL_I586, FEATURE_LEVEL_I686, FEATURE_LEVEL_X86_64_V1, FEATURE_LEVEL_X86_64_V2, FEATURE_LEVEL_X86_64_V3, FEATURE_LEVEL_X86_64_V4, FEATURE_LEVEL_ARM_V1 = 100, FEATURE_LEVEL_ARM_V2, FEATURE_LEVEL_ARM_V3, FEATURE_LEVEL_ARM_V4, FEATURE_LEVEL_ARM_V4T, FEATURE_LEVEL_ARM_V5, FEATURE_LEVEL_ARM_V5T, FEATURE_LEVEL_ARM_V5TE, FEATURE_LEVEL_ARM_V5TEJ, FEATURE_LEVEL_ARM_V6, FEATURE_LEVEL_ARM_V6_M, FEATURE_LEVEL_ARM_V7_A, FEATURE_LEVEL_ARM_V7_M, FEATURE_LEVEL_ARM_V7_R, FEATURE_LEVEL_ARM_V7E_M, FEATURE_LEVEL_ARM_V8_0_A, FEATURE_LEVEL_ARM_V8_0_M, FEATURE_LEVEL_ARM_V8_0_R, FEATURE_LEVEL_ARM_V8_1_A, FEATURE_LEVEL_ARM_V8_1_M, FEATURE_LEVEL_ARM_V8_2_A, FEATURE_LEVEL_ARM_V8_3_A, FEATURE_LEVEL_ARM_V8_4_A, FEATURE_LEVEL_ARM_V8_5_A, FEATURE_LEVEL_ARM_V8_6_A, FEATURE_LEVEL_ARM_V8_7_A, FEATURE_LEVEL_ARM_V8_8_A, FEATURE_LEVEL_ARM_V8_9_A, FEATURE_LEVEL_ARM_V9_0_A, FEATURE_LEVEL_ARM_V9_1_A, FEATURE_LEVEL_ARM_V9_2_A, FEATURE_LEVEL_ARM_V9_3_A, FEATURE_LEVEL_ARM_V9_4_A, FEATURE_LEVEL_ARM_V9_5_A, NUM_FEATURE_LEVELS, FEATURE_LEVEL_UNKNOWN = -1 } CPU feature level. enum cpu_purpose_t { PURPOSE_GENERAL = 0, PURPOSE_PERFORMANCE, PURPOSE_EFFICIENCY, PURPOSE_LP_EFFICIENCY, PURPOSE_U_PERFORMANCE, NUM_CPU_PURPOSES } CPU purpose. enum hypervisor_vendor_t { HYPERVISOR_NONE = 0, HYPERVISOR_BHYVE, HYPERVISOR_HYPERV, HYPERVISOR_KVM, HYPERVISOR_PARALLELS, HYPERVISOR_QEMU, HYPERVISOR_VIRTUALBOX, HYPERVISOR_VMWARE, HYPERVISOR_XEN, NUM_HYPERVISOR_VENDORS, HYPERVISOR_UNKNOWN = -1 } Hypervisor vendor, as guessed from the CPU_FEATURE_HYPERVISOR flag. enum cpu_feature_t { CPU_FEATURE_FPU = 0, CPU_FEATURE_VME, CPU_FEATURE_DE, CPU_FEATURE_PSE, CPU_FEATURE_TSC, CPU_FEATURE_MSR, CPU_FEATURE_PAE, CPU_FEATURE_MCE, CPU_FEATURE_CX8, CPU_FEATURE_APIC, CPU_FEATURE_MTRR, CPU_FEATURE_SEP, CPU_FEATURE_PGE, CPU_FEATURE_MCA, CPU_FEATURE_CMOV, CPU_FEATURE_PAT, CPU_FEATURE_PSE36, CPU_FEATURE_PN, CPU_FEATURE_CLFLUSH, CPU_FEATURE_DTS, CPU_FEATURE_ACPI, CPU_FEATURE_MMX, CPU_FEATURE_FXSR, CPU_FEATURE_SSE, CPU_FEATURE_SSE2, CPU_FEATURE_SS, CPU_FEATURE_HT, CPU_FEATURE_TM, CPU_FEATURE_IA64, CPU_FEATURE_PBE, CPU_FEATURE_PNI, CPU_FEATURE_PCLMUL, CPU_FEATURE_DTS64, CPU_FEATURE_MONITOR, CPU_FEATURE_DS_CPL, CPU_FEATURE_VMX, CPU_FEATURE_SMX, CPU_FEATURE_EST, CPU_FEATURE_TM2, CPU_FEATURE_SSSE3, CPU_FEATURE_CID, CPU_FEATURE_CX16, CPU_FEATURE_XTPR, CPU_FEATURE_PDCM, CPU_FEATURE_DCA, CPU_FEATURE_SSE4_1, CPU_FEATURE_SSE4_2, CPU_FEATURE_SYSCALL, CPU_FEATURE_XD, CPU_FEATURE_MOVBE, CPU_FEATURE_POPCNT, CPU_FEATURE_AES, CPU_FEATURE_XSAVE, CPU_FEATURE_OSXSAVE, CPU_FEATURE_AVX, CPU_FEATURE_MMXEXT, CPU_FEATURE_3DNOW, CPU_FEATURE_3DNOWEXT, CPU_FEATURE_NX, CPU_FEATURE_FXSR_OPT, CPU_FEATURE_RDTSCP, CPU_FEATURE_LM, CPU_FEATURE_LAHF_LM, CPU_FEATURE_CMP_LEGACY, CPU_FEATURE_SVM, CPU_FEATURE_ABM, CPU_FEATURE_MISALIGNSSE, CPU_FEATURE_SSE4A, CPU_FEATURE_3DNOWPREFETCH, CPU_FEATURE_OSVW, CPU_FEATURE_IBS, CPU_FEATURE_SSE5, CPU_FEATURE_SKINIT, CPU_FEATURE_WDT, CPU_FEATURE_TS, CPU_FEATURE_FID, CPU_FEATURE_VID, CPU_FEATURE_TTP, CPU_FEATURE_TM_AMD, CPU_FEATURE_STC, CPU_FEATURE_100MHZSTEPS, CPU_FEATURE_HWPSTATE, CPU_FEATURE_CONSTANT_TSC, CPU_FEATURE_XOP, CPU_FEATURE_FMA3, CPU_FEATURE_FMA4, CPU_FEATURE_TBM, CPU_FEATURE_F16C, CPU_FEATURE_RDRAND, CPU_FEATURE_X2APIC, CPU_FEATURE_CPB, CPU_FEATURE_APERFMPERF, CPU_FEATURE_PFI, CPU_FEATURE_PA, CPU_FEATURE_AVX2, CPU_FEATURE_BMI1, CPU_FEATURE_BMI2, CPU_FEATURE_HLE, CPU_FEATURE_RTM, CPU_FEATURE_AVX512F, CPU_FEATURE_AVX512DQ, CPU_FEATURE_AVX512PF, CPU_FEATURE_AVX512ER, CPU_FEATURE_AVX512CD, CPU_FEATURE_SHA_NI, CPU_FEATURE_AVX512BW, CPU_FEATURE_AVX512VL, CPU_FEATURE_SGX, CPU_FEATURE_RDSEED, CPU_FEATURE_ADX, CPU_FEATURE_AVX512VNNI, CPU_FEATURE_AVX512VBMI, CPU_FEATURE_AVX512VBMI2, CPU_FEATURE_HYPERVISOR, CPU_FEATURE_SWAP, CPU_FEATURE_THUMB, CPU_FEATURE_ADVMULTU, CPU_FEATURE_ADVMULTS, CPU_FEATURE_JAZELLE, CPU_FEATURE_DEBUGV6, CPU_FEATURE_DEBUGV6P1, CPU_FEATURE_THUMB2, CPU_FEATURE_DEBUGV7, CPU_FEATURE_DEBUGV7P1, CPU_FEATURE_THUMBEE, CPU_FEATURE_DIVIDE, CPU_FEATURE_LPAE, CPU_FEATURE_PMUV1, CPU_FEATURE_PMUV2, CPU_FEATURE_ASID16, CPU_FEATURE_ADVSIMD, CPU_FEATURE_CRC32, CPU_FEATURE_CSV2_1P1, CPU_FEATURE_CSV2_1P2, CPU_FEATURE_CSV2_2, CPU_FEATURE_CSV2_3, CPU_FEATURE_DOUBLELOCK, CPU_FEATURE_ETS2, CPU_FEATURE_FP, CPU_FEATURE_MIXEDEND, CPU_FEATURE_MIXEDENDEL0, CPU_FEATURE_PMULL, CPU_FEATURE_PMUV3, CPU_FEATURE_SHA1, CPU_FEATURE_SHA256, CPU_FEATURE_NTLBPA, CPU_FEATURE_HAFDBS, CPU_FEATURE_HPDS, CPU_FEATURE_LOR, CPU_FEATURE_LSE, CPU_FEATURE_PAN, CPU_FEATURE_PMUV3P1, CPU_FEATURE_RDM, CPU_FEATURE_VHE, CPU_FEATURE_VMID16, CPU_FEATURE_AA32HPD, CPU_FEATURE_AA32I8MM, CPU_FEATURE_DPB, CPU_FEATURE_DEBUGV8P2, CPU_FEATURE_F32MM, CPU_FEATURE_F64MM, CPU_FEATURE_FP16, CPU_FEATURE_HPDS2, CPU_FEATURE_I8MM, CPU_FEATURE_IESB, CPU_FEATURE_LPA, CPU_FEATURE_LSMAOC, CPU_FEATURE_LVA, CPU_FEATURE_PAN2, CPU_FEATURE_RAS, CPU_FEATURE_SHA3, CPU_FEATURE_SHA512, CPU_FEATURE_SM3, CPU_FEATURE_SM4, CPU_FEATURE_SPE, CPU_FEATURE_SVE, CPU_FEATURE_TTCNP, CPU_FEATURE_UAO, CPU_FEATURE_XNX, CPU_FEATURE_CCIDX, CPU_FEATURE_CONSTPACFIELD, CPU_FEATURE_EPAC, CPU_FEATURE_FCMA, CPU_FEATURE_FPAC, CPU_FEATURE_FPACCOMBINE, CPU_FEATURE_JSCVT, CPU_FEATURE_LRCPC, CPU_FEATURE_PACIMP, CPU_FEATURE_PACQARMA3, CPU_FEATURE_PACQARMA5, CPU_FEATURE_PAUTH, CPU_FEATURE_SPEV1P1, CPU_FEATURE_AMUV1, CPU_FEATURE_BBM, CPU_FEATURE_DIT, CPU_FEATURE_DEBUGV8P4, CPU_FEATURE_DOTPROD, CPU_FEATURE_DOUBLEFAULT, CPU_FEATURE_FHM, CPU_FEATURE_FLAGM, CPU_FEATURE_IDST, CPU_FEATURE_LRCPC2, CPU_FEATURE_LSE2, CPU_FEATURE_MPAM, CPU_FEATURE_PMUV3P4, CPU_FEATURE_RASV1P1, CPU_FEATURE_S2FWB, CPU_FEATURE_SEL2, CPU_FEATURE_TLBIOS, CPU_FEATURE_TLBIRANGE, CPU_FEATURE_TRF, CPU_FEATURE_TTL, CPU_FEATURE_TTST, CPU_FEATURE_BTI, CPU_FEATURE_CSV2, CPU_FEATURE_CSV3, CPU_FEATURE_DPB2, CPU_FEATURE_E0PD, CPU_FEATURE_EVT, CPU_FEATURE_EXS, CPU_FEATURE_FRINTTS, CPU_FEATURE_FLAGM2, CPU_FEATURE_MTE, CPU_FEATURE_MTE2, CPU_FEATURE_PMUV3P5, CPU_FEATURE_RNG, CPU_FEATURE_RNG_TRAP, CPU_FEATURE_SB, CPU_FEATURE_SPECRES, CPU_FEATURE_SSBS, CPU_FEATURE_SSBS2, CPU_FEATURE_AA32BF16, CPU_FEATURE_AMUV1P1, CPU_FEATURE_BF16, CPU_FEATURE_DGH, CPU_FEATURE_ECV, CPU_FEATURE_FGT, CPU_FEATURE_HPMN0, CPU_FEATURE_MPAMV0P1, CPU_FEATURE_MPAMV1P1, CPU_FEATURE_MTPMU, CPU_FEATURE_PAUTH2, CPU_FEATURE_TWED, CPU_FEATURE_AFP, CPU_FEATURE_EBF16, CPU_FEATURE_HCX, CPU_FEATURE_LPA2, CPU_FEATURE_LS64, CPU_FEATURE_LS64_ACCDATA, CPU_FEATURE_LS64_V, CPU_FEATURE_MTE3, CPU_FEATURE_MTE_ASYM_FAULT, CPU_FEATURE_PAN3, CPU_FEATURE_PMUV3P7, CPU_FEATURE_RPRES, CPU_FEATURE_SPEV1P2, CPU_FEATURE_WFXT, CPU_FEATURE_XS, CPU_FEATURE_CMOW, CPU_FEATURE_DEBUGV8P8, CPU_FEATURE_HBC, CPU_FEATURE_MOPS, CPU_FEATURE_NMI, CPU_FEATURE_PMUV3P8, CPU_FEATURE_SCTLR2, CPU_FEATURE_SPEV1P3, CPU_FEATURE_TCR2, CPU_FEATURE_TIDCP1, CPU_FEATURE_ADERR, CPU_FEATURE_AIE, CPU_FEATURE_ANERR, CPU_FEATURE_ATS1A, CPU_FEATURE_CLRBHB, CPU_FEATURE_CSSC, CPU_FEATURE_DEBUGV8P9, CPU_FEATURE_DOUBLEFAULT2, CPU_FEATURE_ECBHB, CPU_FEATURE_FGT2, CPU_FEATURE_HAFT, CPU_FEATURE_LRCPC3, CPU_FEATURE_MTE4, CPU_FEATURE_MTE_ASYNC, CPU_FEATURE_MTE_CANONICAL_TAGS, CPU_FEATURE_MTE_NO_ADDRESS_TAGS, CPU_FEATURE_MTE_PERM, CPU_FEATURE_MTE_STORE_ONLY, CPU_FEATURE_MTE_TAGGED_FAR, CPU_FEATURE_PFAR, CPU_FEATURE_PMUV3_ICNTR, CPU_FEATURE_PMUV3_SS, CPU_FEATURE_PMUV3P9, CPU_FEATURE_PRFMSLC, CPU_FEATURE_RASV2, CPU_FEATURE_RPRFM, CPU_FEATURE_S1PIE, CPU_FEATURE_S1POE, CPU_FEATURE_S2PIE, CPU_FEATURE_S2POE, CPU_FEATURE_SPECRES2, CPU_FEATURE_SPE_DPFZS, CPU_FEATURE_SPEV1P4, CPU_FEATURE_SPMU, CPU_FEATURE_THE, CPU_FEATURE_SVE2, CPU_FEATURE_SVE_AES, CPU_FEATURE_SVE_BITPERM, CPU_FEATURE_SVE_PMULL128, CPU_FEATURE_SVE_SHA3, CPU_FEATURE_SVE_SM4, CPU_FEATURE_TME, CPU_FEATURE_TRBE, CPU_FEATURE_BRBE, CPU_FEATURE_RME, CPU_FEATURE_SME, CPU_FEATURE_SME_F64F64, CPU_FEATURE_SME_FA64, CPU_FEATURE_SME_I16I64, CPU_FEATURE_BRBEV1P1, CPU_FEATURE_MEC, CPU_FEATURE_SME2, CPU_FEATURE_ABLE, CPU_FEATURE_BWE, CPU_FEATURE_D128, CPU_FEATURE_EBEP, CPU_FEATURE_GCS, CPU_FEATURE_ITE, CPU_FEATURE_LSE128, CPU_FEATURE_LVA3, CPU_FEATURE_SEBEP, CPU_FEATURE_SME2P1, CPU_FEATURE_SME_F16F16, CPU_FEATURE_SVE2P1, CPU_FEATURE_SVE_B16B16, CPU_FEATURE_SYSINSTR128, CPU_FEATURE_SYSREG128, CPU_FEATURE_TRBE_EXT, CPU_FEATURE_ASID2, CPU_FEATURE_BWE2, CPU_FEATURE_CPA, CPU_FEATURE_CPA2, CPU_FEATURE_E2H0, CPU_FEATURE_E3DSE, CPU_FEATURE_ETS3, CPU_FEATURE_FAMINMAX, CPU_FEATURE_FGWTE3, CPU_FEATURE_FP8, CPU_FEATURE_FP8DOT2, CPU_FEATURE_FP8DOT4, CPU_FEATURE_FP8FMA, CPU_FEATURE_FPMR, CPU_FEATURE_HACDBS, CPU_FEATURE_HDBSS, CPU_FEATURE_LUT, CPU_FEATURE_PAUTH_LR, CPU_FEATURE_RME_GPC2, CPU_FEATURE_SME_F8F16, CPU_FEATURE_SME_F8F32, CPU_FEATURE_SME_LUTV2, CPU_FEATURE_SPMU2, CPU_FEATURE_SSVE_FP8DOT2, CPU_FEATURE_SSVE_FP8DOT4, CPU_FEATURE_SSVE_FP8FMA, CPU_FEATURE_STEP2, CPU_FEATURE_TLBIW, NUM_CPU_FEATURES } CPU feature identifiers. enum cpu_hint_t { CPU_HINT_SSE_SIZE_AUTH = 0, NUM_CPU_HINTS } CPU detection hints identifiers. enum cpu_sgx_feature_t { INTEL_SGX1, INTEL_SGX2, NUM_SGX_FEATURES } SGX features flags. enum cpu_error_t { ERR_OK = 0, ERR_NO_CPUID = -1, ERR_NO_RDTSC = -2, ERR_NO_MEM = -3, ERR_OPEN = -4, ERR_BADFMT = -5, ERR_NOT_IMP = -6, ERR_CPU_UNKN = -7, ERR_NO_RDMSR = -8, ERR_NO_DRIVER = -9, ERR_NO_PERMS = -10, ERR_EXTRACT = -11, ERR_HANDLE = -12, ERR_INVMSR = -13, ERR_INVCNB = -14, ERR_HANDLE_R = -15, ERR_INVRANGE = -16, ERR_NOT_FOUND = -17, ERR_IOCTL = -18, ERR_REQUEST = -19 } Describes common library error codes. enum cpu_msrinfo_request_t { INFO_MPERF, INFO_APERF, INFO_MIN_MULTIPLIER, INFO_CUR_MULTIPLIER, INFO_MAX_MULTIPLIER, INFO_TEMPERATURE, INFO_THROTTLING, INFO_VOLTAGE, INFO_BCLK, INFO_BUS_CLOCK }</p><h3>Functions</h3><p>int cpuid_get_total_cpus (void) Returns the total number of logical CPU threads (even if CPUID is not present). int cpuid_present (void) Checks if the CPUID instruction is supported. void cpu_exec_cpuid (uint32_t eax, uint32_t *regs) Executes the CPUID instruction. void cpu_exec_cpuid_ext (uint32_t *regs) Executes the CPUID instruction with the given input registers. int cpuid_get_raw_data (struct cpu_raw_data_t *data) Obtains the raw CPUID data from the current CPU. int cpuid_get_raw_data_core (struct cpu_raw_data_t *data, logical_cpu_t logical_cpu) Obtains the raw CPUID data from the specified CPU. int cpuid_get_all_raw_data (struct cpu_raw_data_array_t *data) Obtains the raw CPUID data from all CPUs. int cpuid_serialize_raw_data (struct cpu_raw_data_t *data, const char *filename) Writes the raw CPUID data to a text file. int cpuid_serialize_all_raw_data (struct cpu_raw_data_array_t *data, const char *filename) Writes all the raw CPUID data to a text file. int cpuid_deserialize_raw_data (struct cpu_raw_data_t *data, const char *filename) Reads raw CPUID data from file. int cpuid_deserialize_all_raw_data (struct cpu_raw_data_array_t *data, const char *filename) Reads all raw CPUID data from file. int cpu_identify (struct cpu_raw_data_t *raw, struct cpu_id_t *data) Identifies the CPU. int cpu_identify_all (struct cpu_raw_data_array_t *raw_array, struct system_id_t *system) Identifies all the CPUs. int cpu_request_core_type (cpu_purpose_t purpose, struct cpu_raw_data_array_t *raw_array, struct cpu_id_t *data) Identifies a given CPU type. const char * cpu_architecture_str (cpu_architecture_t architecture) Returns the short textual representation of a CPU architecture. const char * cpu_feature_level_str (cpu_feature_level_t level) Returns the short textual representation of a CPU feature level. const char * cpu_purpose_str (cpu_purpose_t purpose) Returns the short textual representation of a CPU purpose. char * affinity_mask_str_r (cpu_affinity_mask_t *affinity_mask, char *buffer, uint32_t buffer_len) Returns textual representation of a CPU affinity mask (thread-safe) char * affinity_mask_str (cpu_affinity_mask_t *affinity_mask) Returns textual representation of a CPU affinity mask. const char * cpu_feature_str (cpu_feature_t feature) Returns the short textual representation of a CPU flag. const char * cpuid_error (void) Returns textual description of the last error. void cpu_rdtsc (uint64_t *result) Executes RDTSC. void cpu_tsc_mark (struct cpu_mark_t *mark) Store TSC and timing info. void cpu_tsc_unmark (struct cpu_mark_t *mark) Calculate TSC and timing difference. int cpu_clock_by_mark (struct cpu_mark_t *mark) Calculates the CPU clock. int cpu_clock_by_os (void) Returns the CPU clock, as reported by the OS. int cpu_clock_measure (int millis, int quad_check) Measure the CPU clock frequency. int cpu_clock_by_ic (int millis, int runs) Measure the CPU clock frequency using instruction-counting. int cpu_clock_by_tsc (struct cpu_raw_data_t *raw) Measure the CPU clock frequency using TSC frequency from CPUID. int cpu_clock (void) Get the CPU clock frequency (all-in-one method) struct cpu_epc_t cpuid_get_epc (int index, const struct cpu_raw_data_t *raw) Fetches information about an EPC (Enclave Page Cache) area. const char * cpuid_lib_version (void) Returns the libcpuid version. libcpuid_warn_fn_t cpuid_set_warn_function (libcpuid_warn_fn_t warn_fun) Sets the warning print function. void cpuid_set_verbosiness_level (int level) Sets the verbosiness level. cpu_vendor_t cpuid_get_vendor (void) Obtains the CPU vendor from CPUID from the current CPU. hypervisor_vendor_t cpuid_get_hypervisor (struct cpu_raw_data_t *raw, struct cpu_id_t *data) Obtains the hypervisor vendor from CPUID from the current CPU. void cpuid_get_cpu_list (cpu_vendor_t vendor, struct cpu_list_t *list) Gets a list of all known CPU names from a specific vendor. void cpuid_free_cpu_list (struct cpu_list_t *list) Frees a CPU list. void cpuid_free_raw_data_array (struct cpu_raw_data_array_t *raw_array) Frees a raw array. void cpuid_free_system_id (struct system_id_t *system) Frees a system ID type. struct msr_driver_t * cpu_msr_driver_open (void) Starts/opens a driver, needed to read MSRs (Model Specific Registers) struct msr_driver_t * cpu_msr_driver_open_core (unsigned core_num) Similar to cpu_msr_driver_open, but accept one parameter. int cpu_rdmsr (struct msr_driver_t *handle, uint32_t msr_index, uint64_t *result) Reads a Model-Specific Register (MSR) int cpu_rdmsr_range (struct msr_driver_t *handle, uint32_t msr_index, uint8_t highbit, uint8_t lowbit, uint64_t *result) Similar to cpu_rdmsr, but extract a range of bits. int cpu_msrinfo (struct msr_driver_t *handle, cpu_msrinfo_request_t which) Reads extended CPU information from Model-Specific Registers. int msr_serialize_raw_data (struct msr_driver_t *handle, const char *filename) Writes the raw MSR data to a text file. int cpu_msr_driver_close (struct msr_driver_t *handle) Closes an open MSR driver.</p><h2>Detailed Description</h2>
<p>LibCPUID provides CPU identification.</p>

 <h2>Enumeration Type Documentation</h2> <h3>enum <b>cpu_architecture_t</b></h3>
<p>CPU architecture.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b></b><i>ARCHITECTURE_X86 </i><b></b><i></i></dt> 
<dd>x86 CPU</dd> 
<dt><b></b><i>ARCHITECTURE_ARM </i><b></b><i></i></dt> 
<dd>ARM CPU</dd> 
<dt><b></b><i>NUM_CPU_ARCHITECTURES </i><b></b><i></i></dt> 
<dd>Valid CPU architecture ids: 0..NUM_CPU_ARCHITECTURES - 1</dd>
</dl> <h3>enum <b>cpu_error_t</b></h3>
<p>Describes common library error codes.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b></b><i>ERR_OK </i><b></b><i></i></dt> 
<dd>No error</dd> 
<dt><b></b><i>ERR_NO_CPUID </i><b></b><i></i></dt> 
<dd>CPUID instruction is not supported</dd> 
<dt><b></b><i>ERR_NO_RDTSC </i><b></b><i></i></dt> 
<dd>RDTSC instruction is not supported</dd> 
<dt><b></b><i>ERR_NO_MEM </i><b></b><i></i></dt> 
<dd>Memory allocation failed</dd> 
<dt><b></b><i>ERR_OPEN </i><b></b><i></i></dt> 
<dd>File open operation failed</dd> 
<dt><b></b><i>ERR_BADFMT </i><b></b><i></i></dt> 
<dd>Bad file format</dd> 
<dt><b></b><i>ERR_NOT_IMP </i><b></b><i></i></dt> 
<dd>Not implemented</dd> 
<dt><b></b><i>ERR_CPU_UNKN </i><b></b><i></i></dt> 
<dd>Unsupported processor</dd> 
<dt><b></b><i>ERR_NO_RDMSR </i><b></b><i></i></dt> 
<dd>RDMSR instruction is not supported</dd> 
<dt><b></b><i>ERR_NO_DRIVER </i><b></b><i></i></dt> 
<dd>RDMSR driver error (generic)</dd> 
<dt><b></b><i>ERR_NO_PERMS </i><b></b><i></i></dt> 
<dd>No permissions to install RDMSR driver</dd> 
<dt><b></b><i>ERR_EXTRACT </i><b></b><i></i></dt> 
<dd>Cannot extract RDMSR driver (read only media?)</dd> 
<dt><b></b><i>ERR_HANDLE </i><b></b><i></i></dt> 
<dd>Bad handle</dd> 
<dt><b></b><i>ERR_INVMSR </i><b></b><i></i></dt> 
<dd>Invalid MSR</dd> 
<dt><b></b><i>ERR_INVCNB </i><b></b><i></i></dt> 
<dd>Invalid core number</dd> 
<dt><b></b><i>ERR_HANDLE_R </i><b></b><i></i></dt> 
<dd>Error on handle read</dd> 
<dt><b></b><i>ERR_INVRANGE </i><b></b><i></i></dt> 
<dd>Invalid given range</dd> 
<dt><b></b><i>ERR_NOT_FOUND </i><b></b><i></i></dt> 
<dd>Requested type not found</dd> 
<dt><b></b><i>ERR_IOCTL </i><b></b><i></i></dt> 
<dd>Error on ioctl</dd> 
<dt><b></b><i>ERR_REQUEST </i><b></b><i></i></dt> 
<dd>Invalid request</dd>
</dl> <h3>enum <b>cpu_feature_level_t</b></h3>
<p>CPU feature level.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b></b><i>FEATURE_LEVEL_I386 </i><b></b><i></i></dt> 
<dd>i386</dd> 
<dt><b></b><i>FEATURE_LEVEL_I486 </i><b></b><i></i></dt> 
<dd>i486</dd> 
<dt><b></b><i>FEATURE_LEVEL_I586 </i><b></b><i></i></dt> 
<dd>i586</dd> 
<dt><b></b><i>FEATURE_LEVEL_I686 </i><b></b><i></i></dt> 
<dd>i686</dd> 
<dt><b></b><i>FEATURE_LEVEL_X86_64_V1 </i><b></b><i></i></dt> 
<dd>x86-64-v1</dd> 
<dt><b></b><i>FEATURE_LEVEL_X86_64_V2 </i><b></b><i></i></dt> 
<dd>x86-64-v2</dd> 
<dt><b></b><i>FEATURE_LEVEL_X86_64_V3 </i><b></b><i></i></dt> 
<dd>x86-64-v3</dd> 
<dt><b></b><i>FEATURE_LEVEL_X86_64_V4 </i><b></b><i></i></dt> 
<dd>x86-64-v4</dd> 
<dt><b></b><i>FEATURE_LEVEL_ARM_V1 </i><b></b><i></i></dt> 
<dd>ARMv1</dd> 
<dt><b></b><i>FEATURE_LEVEL_ARM_V2 </i><b></b><i></i></dt> 
<dd>ARMv2</dd> 
<dt><b></b><i>FEATURE_LEVEL_ARM_V3 </i><b></b><i></i></dt> 
<dd>ARMv3</dd> 
<dt><b></b><i>FEATURE_LEVEL_ARM_V4 </i><b></b><i></i></dt> 
<dd>ARMv4</dd> 
<dt><b></b><i>FEATURE_LEVEL_ARM_V4T </i><b></b><i></i></dt> 
<dd>ARMv4T</dd> 
<dt><b></b><i>FEATURE_LEVEL_ARM_V5 </i><b></b><i></i></dt> 
<dd>ARMv5 (obsolete)</dd> 
<dt><b></b><i>FEATURE_LEVEL_ARM_V5T </i><b></b><i></i></dt> 
<dd>ARMv5T</dd> 
<dt><b></b><i>FEATURE_LEVEL_ARM_V5TE </i><b></b><i></i></dt> 
<dd>ARMv5TE</dd> 
<dt><b></b><i>FEATURE_LEVEL_ARM_V5TEJ </i><b></b><i></i></dt> 
<dd>ARMv5TEJ</dd> 
<dt><b></b><i>FEATURE_LEVEL_ARM_V6 </i><b></b><i></i></dt> 
<dd>ARMv6</dd> 
<dt><b></b><i>FEATURE_LEVEL_ARM_V6_M </i><b></b><i></i></dt> 
<dd>ARMv6-M</dd> 
<dt><b></b><i>FEATURE_LEVEL_ARM_V7_A </i><b></b><i></i></dt> 
<dd>ARMv7-A</dd> 
<dt><b></b><i>FEATURE_LEVEL_ARM_V7_M </i><b></b><i></i></dt> 
<dd>ARMv7-M</dd> 
<dt><b></b><i>FEATURE_LEVEL_ARM_V7_R </i><b></b><i></i></dt> 
<dd>ARMv7-R</dd> 
<dt><b></b><i>FEATURE_LEVEL_ARM_V7E_M </i><b></b><i></i></dt> 
<dd>ARMv7E-M</dd> 
<dt><b></b><i>FEATURE_LEVEL_ARM_V8_0_A </i><b></b><i></i></dt> 
<dd>ARMv8.0-A</dd> 
<dt><b></b><i>FEATURE_LEVEL_ARM_V8_0_M </i><b></b><i></i></dt> 
<dd>ARMv8.0-M</dd> 
<dt><b></b><i>FEATURE_LEVEL_ARM_V8_0_R </i><b></b><i></i></dt> 
<dd>ARMv8.0-R</dd> 
<dt><b></b><i>FEATURE_LEVEL_ARM_V8_1_A </i><b></b><i></i></dt> 
<dd>ARMv8.1-A</dd> 
<dt><b></b><i>FEATURE_LEVEL_ARM_V8_1_M </i><b></b><i></i></dt> 
<dd>ARMv8.1-M</dd> 
<dt><b></b><i>FEATURE_LEVEL_ARM_V8_2_A </i><b></b><i></i></dt> 
<dd>ARMv8.2-A</dd> 
<dt><b></b><i>FEATURE_LEVEL_ARM_V8_3_A </i><b></b><i></i></dt> 
<dd>ARMv8.3-A</dd> 
<dt><b></b><i>FEATURE_LEVEL_ARM_V8_4_A </i><b></b><i></i></dt> 
<dd>ARMv8.4-A</dd> 
<dt><b></b><i>FEATURE_LEVEL_ARM_V8_5_A </i><b></b><i></i></dt> 
<dd>ARMv8.5-A</dd> 
<dt><b></b><i>FEATURE_LEVEL_ARM_V8_6_A </i><b></b><i></i></dt> 
<dd>ARMv8.6-A</dd> 
<dt><b></b><i>FEATURE_LEVEL_ARM_V8_7_A </i><b></b><i></i></dt> 
<dd>ARMv8.7-A</dd> 
<dt><b></b><i>FEATURE_LEVEL_ARM_V8_8_A </i><b></b><i></i></dt> 
<dd>ARMv8.8-A</dd> 
<dt><b></b><i>FEATURE_LEVEL_ARM_V8_9_A </i><b></b><i></i></dt> 
<dd>ARMv8.9-A</dd> 
<dt><b></b><i>FEATURE_LEVEL_ARM_V9_0_A </i><b></b><i></i></dt> 
<dd>ARMv9.0-A</dd> 
<dt><b></b><i>FEATURE_LEVEL_ARM_V9_1_A </i><b></b><i></i></dt> 
<dd>ARMv9.1-A</dd> 
<dt><b></b><i>FEATURE_LEVEL_ARM_V9_2_A </i><b></b><i></i></dt> 
<dd>ARMv9.2-A</dd> 
<dt><b></b><i>FEATURE_LEVEL_ARM_V9_3_A </i><b></b><i></i></dt> 
<dd>ARMv9.3-A</dd> 
<dt><b></b><i>FEATURE_LEVEL_ARM_V9_4_A </i><b></b><i></i></dt> 
<dd>ARMv9.4-A</dd> 
<dt><b></b><i>FEATURE_LEVEL_ARM_V9_5_A </i><b></b><i></i></dt> 
<dd>ARMv9.5-A</dd> 
<dt><b></b><i>NUM_FEATURE_LEVELS </i><b></b><i></i></dt> 
<dd>Valid feature level ids: 0..NUM_FEATURE_LEVELS - 1</dd>
</dl> <h3>enum <b>cpu_feature_t</b></h3>
<p>CPU feature identifiers. Usage:</p>

<pre>...
struct cpu_raw_data_t raw;
struct cpu_id_t id;
if (cpuid_get_raw_data(&amp;raw) == 0 &amp;&amp; cpu_identify(&amp;raw, &amp;id) == 0) {
    if (id.flags[CPU_FEATURE_SSE2]) {
        // The CPU has SSE2...
        ...
    } else {
        // no SSE2
    }
} else {
  // processor cannot be determined.
}
</pre>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b></b><i>CPU_FEATURE_FPU </i><b></b><i></i></dt> 
<dd>Floating point unit</dd> 
<dt><b></b><i>CPU_FEATURE_VME </i><b></b><i></i></dt> 
<dd>Virtual mode extension</dd> 
<dt><b></b><i>CPU_FEATURE_DE </i><b></b><i></i></dt> 
<dd>Debugging extension</dd> 
<dt><b></b><i>CPU_FEATURE_PSE </i><b></b><i></i></dt> 
<dd>Page size extension</dd> 
<dt><b></b><i>CPU_FEATURE_TSC </i><b></b><i></i></dt> 
<dd>Time-stamp counter</dd> 
<dt><b></b><i>CPU_FEATURE_MSR </i><b></b><i></i></dt> 
<dd>Model-specific regsisters, RDMSR/WRMSR supported</dd> 
<dt><b></b><i>CPU_FEATURE_PAE </i><b></b><i></i></dt> 
<dd>Physical address extension</dd> 
<dt><b></b><i>CPU_FEATURE_MCE </i><b></b><i></i></dt> 
<dd>Machine check exception</dd> 
<dt><b></b><i>CPU_FEATURE_CX8 </i><b></b><i></i></dt> 
<dd>CMPXCHG8B instruction supported</dd> 
<dt><b></b><i>CPU_FEATURE_APIC </i><b></b><i></i></dt> 
<dd>APIC support</dd> 
<dt><b></b><i>CPU_FEATURE_MTRR </i><b></b><i></i></dt> 
<dd>Memory type range registers</dd> 
<dt><b></b><i>CPU_FEATURE_SEP </i><b></b><i></i></dt> 
<dd>SYSENTER / SYSEXIT instructions supported</dd> 
<dt><b></b><i>CPU_FEATURE_PGE </i><b></b><i></i></dt> 
<dd>Page global enable</dd> 
<dt><b></b><i>CPU_FEATURE_MCA </i><b></b><i></i></dt> 
<dd>Machine check architecture</dd> 
<dt><b></b><i>CPU_FEATURE_CMOV </i><b></b><i></i></dt> 
<dd>CMOVxx instructions supported</dd> 
<dt><b></b><i>CPU_FEATURE_PAT </i><b></b><i></i></dt> 
<dd>Page attribute table</dd> 
<dt><b></b><i>CPU_FEATURE_PSE36 </i><b></b><i></i></dt> 
<dd>36-bit page address extension</dd> 
<dt><b></b><i>CPU_FEATURE_PN </i><b></b><i></i></dt> 
<dd>Processor serial # implemented (Intel P3 only)</dd> 
<dt><b></b><i>CPU_FEATURE_CLFLUSH </i><b></b><i></i></dt> 
<dd>CLFLUSH instruction supported</dd> 
<dt><b></b><i>CPU_FEATURE_DTS </i><b></b><i></i></dt> 
<dd>Debug store supported</dd> 
<dt><b></b><i>CPU_FEATURE_ACPI </i><b></b><i></i></dt> 
<dd>ACPI support (power states)</dd> 
<dt><b></b><i>CPU_FEATURE_MMX </i><b></b><i></i></dt> 
<dd>MMX instruction set supported</dd> 
<dt><b></b><i>CPU_FEATURE_FXSR </i><b></b><i></i></dt> 
<dd>FXSAVE / FXRSTOR supported</dd> 
<dt><b></b><i>CPU_FEATURE_SSE </i><b></b><i></i></dt> 
<dd>Streaming-SIMD Extensions (SSE) supported</dd> 
<dt><b></b><i>CPU_FEATURE_SSE2 </i><b></b><i></i></dt> 
<dd>SSE2 instructions supported</dd> 
<dt><b></b><i>CPU_FEATURE_SS </i><b></b><i></i></dt> 
<dd>Self-snoop</dd> 
<dt><b></b><i>CPU_FEATURE_HT </i><b></b><i></i></dt> 
<dd>Hyper-threading supported (but might be disabled)</dd> 
<dt><b></b><i>CPU_FEATURE_TM </i><b></b><i></i></dt> 
<dd>Thermal monitor</dd> 
<dt><b></b><i>CPU_FEATURE_IA64 </i><b></b><i></i></dt> 
<dd>IA64 supported (Itanium only)</dd> 
<dt><b></b><i>CPU_FEATURE_PBE </i><b></b><i></i></dt> 
<dd>Pending-break enable</dd> 
<dt><b></b><i>CPU_FEATURE_PNI </i><b></b><i></i></dt> 
<dd>PNI (SSE3) instructions supported</dd> 
<dt><b></b><i>CPU_FEATURE_PCLMUL </i><b></b><i></i></dt> 
<dd>PCLMULQDQ instruction supported</dd> 
<dt><b></b><i>CPU_FEATURE_DTS64 </i><b></b><i></i></dt> 
<dd>64-bit Debug store supported</dd> 
<dt><b></b><i>CPU_FEATURE_MONITOR </i><b></b><i></i></dt> 
<dd>MONITOR / MWAIT supported</dd> 
<dt><b></b><i>CPU_FEATURE_DS_CPL </i><b></b><i></i></dt> 
<dd>CPL Qualified Debug Store</dd> 
<dt><b></b><i>CPU_FEATURE_VMX </i><b></b><i></i></dt> 
<dd>Virtualization technology supported</dd> 
<dt><b></b><i>CPU_FEATURE_SMX </i><b></b><i></i></dt> 
<dd>Safer mode exceptions</dd> 
<dt><b></b><i>CPU_FEATURE_EST </i><b></b><i></i></dt> 
<dd>Enhanced SpeedStep</dd> 
<dt><b></b><i>CPU_FEATURE_TM2 </i><b></b><i></i></dt> 
<dd>Thermal monitor 2</dd> 
<dt><b></b><i>CPU_FEATURE_SSSE3 </i><b></b><i></i></dt> 
<dd>SSSE3 instructionss supported (this is different from SSE3!)</dd> 
<dt><b></b><i>CPU_FEATURE_CID </i><b></b><i></i></dt> 
<dd>Context ID supported</dd> 
<dt><b></b><i>CPU_FEATURE_CX16 </i><b></b><i></i></dt> 
<dd>CMPXCHG16B instruction supported</dd> 
<dt><b></b><i>CPU_FEATURE_XTPR </i><b></b><i></i></dt> 
<dd>Send Task Priority Messages disable</dd> 
<dt><b></b><i>CPU_FEATURE_PDCM </i><b></b><i></i></dt> 
<dd>Performance capabilities MSR supported</dd> 
<dt><b></b><i>CPU_FEATURE_DCA </i><b></b><i></i></dt> 
<dd>Direct cache access supported</dd> 
<dt><b></b><i>CPU_FEATURE_SSE4_1 </i><b></b><i></i></dt> 
<dd>SSE 4.1 instructions supported</dd> 
<dt><b></b><i>CPU_FEATURE_SSE4_2 </i><b></b><i></i></dt> 
<dd>SSE 4.2 instructions supported</dd> 
<dt><b></b><i>CPU_FEATURE_SYSCALL </i><b></b><i></i></dt> 
<dd>SYSCALL / SYSRET instructions supported</dd> 
<dt><b></b><i>CPU_FEATURE_XD </i><b></b><i></i></dt> 
<dd>Execute disable bit supported</dd> 
<dt><b></b><i>CPU_FEATURE_MOVBE </i><b></b><i></i></dt> 
<dd>MOVBE instruction supported</dd> 
<dt><b></b><i>CPU_FEATURE_POPCNT </i><b></b><i></i></dt> 
<dd>POPCNT instruction supported</dd> 
<dt><b></b><i>CPU_FEATURE_AES </i><b></b><i></i></dt> 
<dd>AES* instructions supported</dd> 
<dt><b></b><i>CPU_FEATURE_XSAVE </i><b></b><i></i></dt> 
<dd>XSAVE/XRSTOR/etc instructions supported</dd> 
<dt><b></b><i>CPU_FEATURE_OSXSAVE </i><b></b><i></i></dt> 
<dd>non-privileged copy of OSXSAVE supported</dd> 
<dt><b></b><i>CPU_FEATURE_AVX </i><b></b><i></i></dt> 
<dd>Advanced vector extensions supported</dd> 
<dt><b></b><i>CPU_FEATURE_MMXEXT </i><b></b><i></i></dt> 
<dd>AMD MMX-extended instructions supported</dd> 
<dt><b></b><i>CPU_FEATURE_3DNOW </i><b></b><i></i></dt> 
<dd>AMD 3DNow! instructions supported</dd> 
<dt><b></b><i>CPU_FEATURE_3DNOWEXT </i><b></b><i></i></dt> 
<dd>AMD 3DNow! extended instructions supported</dd> 
<dt><b></b><i>CPU_FEATURE_NX </i><b></b><i></i></dt> 
<dd>No-execute bit supported</dd> 
<dt><b></b><i>CPU_FEATURE_FXSR_OPT </i><b></b><i></i></dt> 
<dd>FFXSR: FXSAVE and FXRSTOR optimizations</dd> 
<dt><b></b><i>CPU_FEATURE_RDTSCP </i><b></b><i></i></dt> 
<dd>RDTSCP instruction supported (AMD-only)</dd> 
<dt><b></b><i>CPU_FEATURE_LM </i><b></b><i></i></dt> 
<dd>Long mode (x86_64/EM64T) supported</dd> 
<dt><b></b><i>CPU_FEATURE_LAHF_LM </i><b></b><i></i></dt> 
<dd>LAHF/SAHF supported in 64-bit mode</dd> 
<dt><b></b><i>CPU_FEATURE_CMP_LEGACY </i><b></b><i></i></dt> 
<dd>core multi-processing legacy mode</dd> 
<dt><b></b><i>CPU_FEATURE_SVM </i><b></b><i></i></dt> 
<dd>AMD Secure virtual machine</dd> 
<dt><b></b><i>CPU_FEATURE_ABM </i><b></b><i></i></dt> 
<dd>LZCNT instruction support</dd> 
<dt><b></b><i>CPU_FEATURE_MISALIGNSSE </i><b></b><i></i></dt> 
<dd>Misaligned SSE supported</dd> 
<dt><b></b><i>CPU_FEATURE_SSE4A </i><b></b><i></i></dt> 
<dd>SSE 4a from AMD</dd> 
<dt><b></b><i>CPU_FEATURE_3DNOWPREFETCH </i><b></b><i></i></dt> 
<dd>PREFETCH/PREFETCHW support</dd> 
<dt><b></b><i>CPU_FEATURE_OSVW </i><b></b><i></i></dt> 
<dd>OS Visible Workaround (AMD)</dd> 
<dt><b></b><i>CPU_FEATURE_IBS </i><b></b><i></i></dt> 
<dd>Instruction-based sampling</dd> 
<dt><b></b><i>CPU_FEATURE_SSE5 </i><b></b><i></i></dt> 
<dd>SSE 5 instructions supported (deprecated, will never be 1)</dd> 
<dt><b></b><i>CPU_FEATURE_SKINIT </i><b></b><i></i></dt> 
<dd>SKINIT / STGI supported</dd> 
<dt><b></b><i>CPU_FEATURE_WDT </i><b></b><i></i></dt> 
<dd>Watchdog timer support</dd> 
<dt><b></b><i>CPU_FEATURE_TS </i><b></b><i></i></dt> 
<dd>Temperature sensor</dd> 
<dt><b></b><i>CPU_FEATURE_FID </i><b></b><i></i></dt> 
<dd>Frequency ID control</dd> 
<dt><b></b><i>CPU_FEATURE_VID </i><b></b><i></i></dt> 
<dd>Voltage ID control</dd> 
<dt><b></b><i>CPU_FEATURE_TTP </i><b></b><i></i></dt> 
<dd>THERMTRIP</dd> 
<dt><b></b><i>CPU_FEATURE_TM_AMD </i><b></b><i></i></dt> 
<dd>AMD-specified hardware thermal control</dd> 
<dt><b></b><i>CPU_FEATURE_STC </i><b></b><i></i></dt> 
<dd>Software thermal control</dd> 
<dt><b></b><i>CPU_FEATURE_100MHZSTEPS </i><b></b><i></i></dt> 
<dd>100 MHz multiplier control</dd> 
<dt><b></b><i>CPU_FEATURE_HWPSTATE </i><b></b><i></i></dt> 
<dd>Hardware P-state control</dd> 
<dt><b></b><i>CPU_FEATURE_CONSTANT_TSC </i><b></b><i></i></dt> 
<dd>TSC ticks at constant rate</dd> 
<dt><b></b><i>CPU_FEATURE_XOP </i><b></b><i></i></dt> 
<dd>The XOP instruction set (same as the old CPU_FEATURE_SSE5)</dd> 
<dt><b></b><i>CPU_FEATURE_FMA3 </i><b></b><i></i></dt> 
<dd>The FMA3 instruction set</dd> 
<dt><b></b><i>CPU_FEATURE_FMA4 </i><b></b><i></i></dt> 
<dd>The FMA4 instruction set</dd> 
<dt><b></b><i>CPU_FEATURE_TBM </i><b></b><i></i></dt> 
<dd>Trailing bit manipulation instruction support</dd> 
<dt><b></b><i>CPU_FEATURE_F16C </i><b></b><i></i></dt> 
<dd>16-bit FP convert instruction support</dd> 
<dt><b></b><i>CPU_FEATURE_RDRAND </i><b></b><i></i></dt> 
<dd>RdRand instruction</dd> 
<dt><b></b><i>CPU_FEATURE_X2APIC </i><b></b><i></i></dt> 
<dd>x2APIC, APIC_BASE.EXTD, MSRs 0000_0800h...0000_0BFFh 64-bit ICR (+030h but not +031h), no DFR (+00Eh), SELF_IPI (+040h) also see standard level 0000_000Bh</dd> 
<dt><b></b><i>CPU_FEATURE_CPB </i><b></b><i></i></dt> 
<dd>Core performance boost</dd> 
<dt><b></b><i>CPU_FEATURE_APERFMPERF </i><b></b><i></i></dt> 
<dd>MPERF/APERF MSRs support</dd> 
<dt><b></b><i>CPU_FEATURE_PFI </i><b></b><i></i></dt> 
<dd>Processor Feedback Interface support</dd> 
<dt><b></b><i>CPU_FEATURE_PA </i><b></b><i></i></dt> 
<dd>Processor accumulator</dd> 
<dt><b></b><i>CPU_FEATURE_AVX2 </i><b></b><i></i></dt> 
<dd>AVX2 instructions</dd> 
<dt><b></b><i>CPU_FEATURE_BMI1 </i><b></b><i></i></dt> 
<dd>BMI1 instructions</dd> 
<dt><b></b><i>CPU_FEATURE_BMI2 </i><b></b><i></i></dt> 
<dd>BMI2 instructions</dd> 
<dt><b></b><i>CPU_FEATURE_HLE </i><b></b><i></i></dt> 
<dd>Hardware Lock Elision prefixes</dd> 
<dt><b></b><i>CPU_FEATURE_RTM </i><b></b><i></i></dt> 
<dd>Restricted Transactional Memory instructions</dd> 
<dt><b></b><i>CPU_FEATURE_AVX512F </i><b></b><i></i></dt> 
<dd>AVX-512 Foundation</dd> 
<dt><b></b><i>CPU_FEATURE_AVX512DQ </i><b></b><i></i></dt> 
<dd>AVX-512 Double/Quad granular insns</dd> 
<dt><b></b><i>CPU_FEATURE_AVX512PF </i><b></b><i></i></dt> 
<dd>AVX-512 Prefetch</dd> 
<dt><b></b><i>CPU_FEATURE_AVX512ER </i><b></b><i></i></dt> 
<dd>AVX-512 Exponential/Reciprocal</dd> 
<dt><b></b><i>CPU_FEATURE_AVX512CD </i><b></b><i></i></dt> 
<dd>AVX-512 Conflict detection</dd> 
<dt><b></b><i>CPU_FEATURE_SHA_NI </i><b></b><i></i></dt> 
<dd>SHA-1/SHA-256 instructions</dd> 
<dt><b></b><i>CPU_FEATURE_AVX512BW </i><b></b><i></i></dt> 
<dd>AVX-512 Byte/Word granular insns</dd> 
<dt><b></b><i>CPU_FEATURE_AVX512VL </i><b></b><i></i></dt> 
<dd>AVX-512 128/256 vector length extensions</dd> 
<dt><b></b><i>CPU_FEATURE_SGX </i><b></b><i></i></dt> 
<dd>SGX extensions. Non-autoritative, check cpu_id_t::sgx::present to verify presence</dd> 
<dt><b></b><i>CPU_FEATURE_RDSEED </i><b></b><i></i></dt> 
<dd>RDSEED instruction</dd> 
<dt><b></b><i>CPU_FEATURE_ADX </i><b></b><i></i></dt> 
<dd>ADX extensions (arbitrary precision)</dd> 
<dt><b></b><i>CPU_FEATURE_AVX512VNNI </i><b></b><i></i></dt> 
<dd>AVX-512 Vector Neural Network Instructions</dd> 
<dt><b></b><i>CPU_FEATURE_AVX512VBMI </i><b></b><i></i></dt> 
<dd>AVX-512 Vector Bit ManipulationInstructions (version 1)</dd> 
<dt><b></b><i>CPU_FEATURE_AVX512VBMI2 </i><b></b><i></i></dt> 
<dd>AVX-512 Vector Bit ManipulationInstructions (version 2)</dd> 
<dt><b></b><i>CPU_FEATURE_HYPERVISOR </i><b></b><i></i></dt> 
<dd>Hypervisor present (always zero on physical CPUs)</dd> 
<dt><b></b><i>CPU_FEATURE_SWAP </i><b></b><i></i></dt> 
<dd>ARM: Swap instructions in the ARM instruction set</dd> 
<dt><b></b><i>CPU_FEATURE_THUMB </i><b></b><i></i></dt> 
<dd>ARM: Thumb instruction set support</dd> 
<dt><b></b><i>CPU_FEATURE_ADVMULTU </i><b></b><i></i></dt> 
<dd>ARM: Advanced unsigned Multiply instructions</dd> 
<dt><b></b><i>CPU_FEATURE_ADVMULTS </i><b></b><i></i></dt> 
<dd>ARM: Advanced signed Multiply instructions</dd> 
<dt><b></b><i>CPU_FEATURE_JAZELLE </i><b></b><i></i></dt> 
<dd>ARM: Jazelle extension support</dd> 
<dt><b></b><i>CPU_FEATURE_DEBUGV6 </i><b></b><i></i></dt> 
<dd>ARM: Support for v6 Debug architecture</dd> 
<dt><b></b><i>CPU_FEATURE_DEBUGV6P1 </i><b></b><i></i></dt> 
<dd>ARM: Support for v6.1 Debug architecture</dd> 
<dt><b></b><i>CPU_FEATURE_THUMB2 </i><b></b><i></i></dt> 
<dd>ARM: Thumb-2, instruction set support</dd> 
<dt><b></b><i>CPU_FEATURE_DEBUGV7 </i><b></b><i></i></dt> 
<dd>ARM: Support for v7 Debug architecture</dd> 
<dt><b></b><i>CPU_FEATURE_DEBUGV7P1 </i><b></b><i></i></dt> 
<dd>ARM: Support for v7.1 Debug architecture</dd> 
<dt><b></b><i>CPU_FEATURE_THUMBEE </i><b></b><i></i></dt> 
<dd>ARM: ThumbEE instruction set support</dd> 
<dt><b></b><i>CPU_FEATURE_DIVIDE </i><b></b><i></i></dt> 
<dd>ARM: Divide instructions</dd> 
<dt><b></b><i>CPU_FEATURE_LPAE </i><b></b><i></i></dt> 
<dd>ARM: Large Physical Address Extension</dd> 
<dt><b></b><i>CPU_FEATURE_PMUV1 </i><b></b><i></i></dt> 
<dd>ARM: PMU extension version 1</dd> 
<dt><b></b><i>CPU_FEATURE_PMUV2 </i><b></b><i></i></dt> 
<dd>ARM: PMU extension version 2</dd> 
<dt><b></b><i>CPU_FEATURE_ASID16 </i><b></b><i></i></dt> 
<dd>ARM: 16 bit ASID</dd> 
<dt><b></b><i>CPU_FEATURE_ADVSIMD </i><b></b><i></i></dt> 
<dd>ARM: Advanced SIMD Extension</dd> 
<dt><b></b><i>CPU_FEATURE_CRC32 </i><b></b><i></i></dt> 
<dd>ARM: CRC32 instructions</dd> 
<dt><b></b><i>CPU_FEATURE_CSV2_1P1 </i><b></b><i></i></dt> 
<dd>ARM: Cache Speculation Variant 2</dd> 
<dt><b></b><i>CPU_FEATURE_CSV2_1P2 </i><b></b><i></i></dt> 
<dd>ARM: Cache Speculation Variant 2 version 1.2</dd> 
<dt><b></b><i>CPU_FEATURE_CSV2_2 </i><b></b><i></i></dt> 
<dd>ARM: Cache Speculation Variant 2 version 2</dd> 
<dt><b></b><i>CPU_FEATURE_CSV2_3 </i><b></b><i></i></dt> 
<dd>ARM: Cache Speculation Variant 2 version 3</dd> 
<dt><b></b><i>CPU_FEATURE_DOUBLELOCK </i><b></b><i></i></dt> 
<dd>ARM: Double Lock</dd> 
<dt><b></b><i>CPU_FEATURE_ETS2 </i><b></b><i></i></dt> 
<dd>ARM: Enhanced Translation Synchronization</dd> 
<dt><b></b><i>CPU_FEATURE_FP </i><b></b><i></i></dt> 
<dd>ARM: Floating Point extensions</dd> 
<dt><b></b><i>CPU_FEATURE_MIXEDEND </i><b></b><i></i></dt> 
<dd>ARM: Mixed-endian support</dd> 
<dt><b></b><i>CPU_FEATURE_MIXEDENDEL0 </i><b></b><i></i></dt> 
<dd>ARM: Mixed-endian support at EL0</dd> 
<dt><b></b><i>CPU_FEATURE_PMULL </i><b></b><i></i></dt> 
<dd>ARM: Advanced SIMD PMULL instructions</dd> 
<dt><b></b><i>CPU_FEATURE_PMUV3 </i><b></b><i></i></dt> 
<dd>ARM: PMU extension version 3</dd> 
<dt><b></b><i>CPU_FEATURE_SHA1 </i><b></b><i></i></dt> 
<dd>ARM: Advanced SIMD SHA1 instructions</dd> 
<dt><b></b><i>CPU_FEATURE_SHA256 </i><b></b><i></i></dt> 
<dd>ARM: Advanced SIMD SHA256 instructions</dd> 
<dt><b></b><i>CPU_FEATURE_NTLBPA </i><b></b><i></i></dt> 
<dd>ARM: Intermediate caching of translation table walks</dd> 
<dt><b></b><i>CPU_FEATURE_HAFDBS </i><b></b><i></i></dt> 
<dd>ARM: Hardware management of the Access flag and dirty state</dd> 
<dt><b></b><i>CPU_FEATURE_HPDS </i><b></b><i></i></dt> 
<dd>ARM: Hierarchical permission disables in translations tables</dd> 
<dt><b></b><i>CPU_FEATURE_LOR </i><b></b><i></i></dt> 
<dd>ARM: Limited ordering regions</dd> 
<dt><b></b><i>CPU_FEATURE_LSE </i><b></b><i></i></dt> 
<dd>ARM: Large System Extensions</dd> 
<dt><b></b><i>CPU_FEATURE_PAN </i><b></b><i></i></dt> 
<dd>ARM: Privileged access never</dd> 
<dt><b></b><i>CPU_FEATURE_PMUV3P1 </i><b></b><i></i></dt> 
<dd>ARM: Armv8.1 PMU extensions</dd> 
<dt><b></b><i>CPU_FEATURE_RDM </i><b></b><i></i></dt> 
<dd>ARM: Advanced SIMD rounding double multiply accumulate instructions</dd> 
<dt><b></b><i>CPU_FEATURE_VHE </i><b></b><i></i></dt> 
<dd>ARM: Virtualization Host Extensions</dd> 
<dt><b></b><i>CPU_FEATURE_VMID16 </i><b></b><i></i></dt> 
<dd>ARM: 16-bit VMID</dd> 
<dt><b></b><i>CPU_FEATURE_AA32HPD </i><b></b><i></i></dt> 
<dd>ARM: AArch32 Hierarchical permission disables</dd> 
<dt><b></b><i>CPU_FEATURE_AA32I8MM </i><b></b><i></i></dt> 
<dd>ARM: AArch32 Int8 matrix multiplication instructions</dd> 
<dt><b></b><i>CPU_FEATURE_DPB </i><b></b><i></i></dt> 
<dd>ARM: DC CVAP instruction</dd> 
<dt><b></b><i>CPU_FEATURE_DEBUGV8P2 </i><b></b><i></i></dt> 
<dd>ARM: Debug v8.2</dd> 
<dt><b></b><i>CPU_FEATURE_F32MM </i><b></b><i></i></dt> 
<dd>ARM: Single-precision Matrix Multiplication</dd> 
<dt><b></b><i>CPU_FEATURE_F64MM </i><b></b><i></i></dt> 
<dd>ARM: Double-precision Matrix Multiplication</dd> 
<dt><b></b><i>CPU_FEATURE_FP16 </i><b></b><i></i></dt> 
<dd>ARM: Half-precision floating-point data processing</dd> 
<dt><b></b><i>CPU_FEATURE_HPDS2 </i><b></b><i></i></dt> 
<dd>ARM: Hierarchical permission disables</dd> 
<dt><b></b><i>CPU_FEATURE_I8MM </i><b></b><i></i></dt> 
<dd>ARM: AArch64 Int8 matrix multiplication instructions</dd> 
<dt><b></b><i>CPU_FEATURE_IESB </i><b></b><i></i></dt> 
<dd>ARM: Implicit Error Synchronization event</dd> 
<dt><b></b><i>CPU_FEATURE_LPA </i><b></b><i></i></dt> 
<dd>ARM: Large PA and IPA support</dd> 
<dt><b></b><i>CPU_FEATURE_LSMAOC </i><b></b><i></i></dt> 
<dd>ARM: AArch32 Load/Store Multiple instruction atomicity and ordering controls</dd> 
<dt><b></b><i>CPU_FEATURE_LVA </i><b></b><i></i></dt> 
<dd>ARM: Large VA support</dd> 
<dt><b></b><i>CPU_FEATURE_PAN2 </i><b></b><i></i></dt> 
<dd>ARM: AT S1E1R and AT S1E1W instruction variants affected by PSTATE.PAN</dd> 
<dt><b></b><i>CPU_FEATURE_RAS </i><b></b><i></i></dt> 
<dd>ARM: Reliability, Availability and Serviceability (RAS) Extension</dd> 
<dt><b></b><i>CPU_FEATURE_SHA3 </i><b></b><i></i></dt> 
<dd>ARM: Advanced SIMD SHA3 instructions</dd> 
<dt><b></b><i>CPU_FEATURE_SHA512 </i><b></b><i></i></dt> 
<dd>ARM: Advanced SIMD SHA512 instructions</dd> 
<dt><b></b><i>CPU_FEATURE_SM3 </i><b></b><i></i></dt> 
<dd>ARM: Advanced SIMD SM3 instructions</dd> 
<dt><b></b><i>CPU_FEATURE_SM4 </i><b></b><i></i></dt> 
<dd>ARM: Advanced SIMD SM4 instructions</dd> 
<dt><b></b><i>CPU_FEATURE_SPE </i><b></b><i></i></dt> 
<dd>ARM: Statistical Profiling Extension</dd> 
<dt><b></b><i>CPU_FEATURE_SVE </i><b></b><i></i></dt> 
<dd>ARM: Scalable Vector Extension</dd> 
<dt><b></b><i>CPU_FEATURE_TTCNP </i><b></b><i></i></dt> 
<dd>ARM: Translation table Common not private translations</dd> 
<dt><b></b><i>CPU_FEATURE_UAO </i><b></b><i></i></dt> 
<dd>ARM: Unprivileged Access Override control</dd> 
<dt><b></b><i>CPU_FEATURE_XNX </i><b></b><i></i></dt> 
<dd>ARM: Translation table stage 2 Unprivileged Execute-never</dd> 
<dt><b></b><i>CPU_FEATURE_CCIDX </i><b></b><i></i></dt> 
<dd>ARM: Extended cache index</dd> 
<dt><b></b><i>CPU_FEATURE_CONSTPACFIELD </i><b></b><i></i></dt> 
<dd>ARM: PAC algorithm enhancement</dd> 
<dt><b></b><i>CPU_FEATURE_EPAC </i><b></b><i></i></dt> 
<dd>ARM: Enhanced pointer authentication</dd> 
<dt><b></b><i>CPU_FEATURE_FCMA </i><b></b><i></i></dt> 
<dd>ARM: Floating-point complex number instructions</dd> 
<dt><b></b><i>CPU_FEATURE_FPAC </i><b></b><i></i></dt> 
<dd>ARM: Faulting on AUT* instructions</dd> 
<dt><b></b><i>CPU_FEATURE_FPACCOMBINE </i><b></b><i></i></dt> 
<dd>ARM: Faulting on combined pointer authentication instructions</dd> 
<dt><b></b><i>CPU_FEATURE_JSCVT </i><b></b><i></i></dt> 
<dd>ARM: JavaScript conversion instructions</dd> 
<dt><b></b><i>CPU_FEATURE_LRCPC </i><b></b><i></i></dt> 
<dd>ARM: Load-Acquire RCpc instructions</dd> 
<dt><b></b><i>CPU_FEATURE_PACIMP </i><b></b><i></i></dt> 
<dd>ARM: Pointer authentication - IMPLEMENTATION DEFINED algorithm</dd> 
<dt><b></b><i>CPU_FEATURE_PACQARMA3 </i><b></b><i></i></dt> 
<dd>ARM: Pointer authentication - QARMA3 algorithm</dd> 
<dt><b></b><i>CPU_FEATURE_PACQARMA5 </i><b></b><i></i></dt> 
<dd>ARM: Pointer authentication - QARMA5 algorithm</dd> 
<dt><b></b><i>CPU_FEATURE_PAUTH </i><b></b><i></i></dt> 
<dd>ARM: Pointer authentication</dd> 
<dt><b></b><i>CPU_FEATURE_SPEV1P1 </i><b></b><i></i></dt> 
<dd>ARM: Statistical Profiling Extension version 1</dd> 
<dt><b></b><i>CPU_FEATURE_AMUV1 </i><b></b><i></i></dt> 
<dd>ARM: Activity Monitors Extension version 1</dd> 
<dt><b></b><i>CPU_FEATURE_BBM </i><b></b><i></i></dt> 
<dd>ARM: Translation table break-before-make levels</dd> 
<dt><b></b><i>CPU_FEATURE_DIT </i><b></b><i></i></dt> 
<dd>ARM: Data Independent Timing instructions</dd> 
<dt><b></b><i>CPU_FEATURE_DEBUGV8P4 </i><b></b><i></i></dt> 
<dd>ARM: Debug v8.4</dd> 
<dt><b></b><i>CPU_FEATURE_DOTPROD </i><b></b><i></i></dt> 
<dd>ARM: Advanced SIMD dot product instructions</dd> 
<dt><b></b><i>CPU_FEATURE_DOUBLEFAULT </i><b></b><i></i></dt> 
<dd>ARM: Double Fault Extension</dd> 
<dt><b></b><i>CPU_FEATURE_FHM </i><b></b><i></i></dt> 
<dd>ARM: Floating-point half-precision to single-precision multiply-add instructions</dd> 
<dt><b></b><i>CPU_FEATURE_FLAGM </i><b></b><i></i></dt> 
<dd>ARM: Condition flag manipulation instructions</dd> 
<dt><b></b><i>CPU_FEATURE_IDST </i><b></b><i></i></dt> 
<dd>ARM: ID space trap handling</dd> 
<dt><b></b><i>CPU_FEATURE_LRCPC2 </i><b></b><i></i></dt> 
<dd>ARM: Load-Acquire RCpc instructions version 2</dd> 
<dt><b></b><i>CPU_FEATURE_LSE2 </i><b></b><i></i></dt> 
<dd>ARM: Large System Extensions version 2</dd> 
<dt><b></b><i>CPU_FEATURE_MPAM </i><b></b><i></i></dt> 
<dd>ARM: Memory Partitioning and Monitoring Extension</dd> 
<dt><b></b><i>CPU_FEATURE_PMUV3P4 </i><b></b><i></i></dt> 
<dd>ARM: Arm8.4 PMU extensions</dd> 
<dt><b></b><i>CPU_FEATURE_RASV1P1 </i><b></b><i></i></dt> 
<dd>ARM: RAS extension v1.1</dd> 
<dt><b></b><i>CPU_FEATURE_S2FWB </i><b></b><i></i></dt> 
<dd>ARM: Stage 2 forced Write-Back</dd> 
<dt><b></b><i>CPU_FEATURE_SEL2 </i><b></b><i></i></dt> 
<dd>ARM: Secure EL2</dd> 
<dt><b></b><i>CPU_FEATURE_TLBIOS </i><b></b><i></i></dt> 
<dd>ARM: TLB invalidate instructions in Outer Shareable domain</dd> 
<dt><b></b><i>CPU_FEATURE_TLBIRANGE </i><b></b><i></i></dt> 
<dd>ARM: TLB invalidate range instructions</dd> 
<dt><b></b><i>CPU_FEATURE_TRF </i><b></b><i></i></dt> 
<dd>ARM: Self-hosted Trace extensions</dd> 
<dt><b></b><i>CPU_FEATURE_TTL </i><b></b><i></i></dt> 
<dd>ARM: Translation Table Level</dd> 
<dt><b></b><i>CPU_FEATURE_TTST </i><b></b><i></i></dt> 
<dd>ARM: Small translation tables</dd> 
<dt><b></b><i>CPU_FEATURE_BTI </i><b></b><i></i></dt> 
<dd>ARM: Branch Target Identification</dd> 
<dt><b></b><i>CPU_FEATURE_CSV2 </i><b></b><i></i></dt> 
<dd>ARM: Cache Speculation Variant 2</dd> 
<dt><b></b><i>CPU_FEATURE_CSV3 </i><b></b><i></i></dt> 
<dd>ARM: Cache Speculation Variant 3</dd> 
<dt><b></b><i>CPU_FEATURE_DPB2 </i><b></b><i></i></dt> 
<dd>ARM: DC CVADP instruction</dd> 
<dt><b></b><i>CPU_FEATURE_E0PD </i><b></b><i></i></dt> 
<dd>ARM: Preventing EL0 access to halves of address maps</dd> 
<dt><b></b><i>CPU_FEATURE_EVT </i><b></b><i></i></dt> 
<dd>ARM: Enhanced Virtualization Traps</dd> 
<dt><b></b><i>CPU_FEATURE_EXS </i><b></b><i></i></dt> 
<dd>ARM: Context synchronization and exception handling</dd> 
<dt><b></b><i>CPU_FEATURE_FRINTTS </i><b></b><i></i></dt> 
<dd>ARM: Floating-point to integer instructions</dd> 
<dt><b></b><i>CPU_FEATURE_FLAGM2 </i><b></b><i></i></dt> 
<dd>ARM: Enhancements to flag manipulation instructions</dd> 
<dt><b></b><i>CPU_FEATURE_MTE </i><b></b><i></i></dt> 
<dd>ARM: Memory Tagging Extension</dd> 
<dt><b></b><i>CPU_FEATURE_MTE2 </i><b></b><i></i></dt> 
<dd>ARM: Memory Tagging Extension</dd> 
<dt><b></b><i>CPU_FEATURE_PMUV3P5 </i><b></b><i></i></dt> 
<dd>ARM: Arm8.5 PMU extensions</dd> 
<dt><b></b><i>CPU_FEATURE_RNG </i><b></b><i></i></dt> 
<dd>ARM: Random number generator</dd> 
<dt><b></b><i>CPU_FEATURE_RNG_TRAP </i><b></b><i></i></dt> 
<dd>ARM: Trapping support for RNDR/RNDRRS</dd> 
<dt><b></b><i>CPU_FEATURE_SB </i><b></b><i></i></dt> 
<dd>ARM: Speculation Barrier</dd> 
<dt><b></b><i>CPU_FEATURE_SPECRES </i><b></b><i></i></dt> 
<dd>ARM: Speculation restriction instructions</dd> 
<dt><b></b><i>CPU_FEATURE_SSBS </i><b></b><i></i></dt> 
<dd>ARM: Speculative Store Bypass Safe</dd> 
<dt><b></b><i>CPU_FEATURE_SSBS2 </i><b></b><i></i></dt> 
<dd>ARM: MRS and MSR instructions for SSBS version 2</dd> 
<dt><b></b><i>CPU_FEATURE_AA32BF16 </i><b></b><i></i></dt> 
<dd>ARM: AArch32 BFloat16 instructions</dd> 
<dt><b></b><i>CPU_FEATURE_AMUV1P1 </i><b></b><i></i></dt> 
<dd>ARM: Activity Monitors Extension version 1.1</dd> 
<dt><b></b><i>CPU_FEATURE_BF16 </i><b></b><i></i></dt> 
<dd>ARM: AArch64 BFloat16 instructions</dd> 
<dt><b></b><i>CPU_FEATURE_DGH </i><b></b><i></i></dt> 
<dd>ARM: Data Gathering Hint</dd> 
<dt><b></b><i>CPU_FEATURE_ECV </i><b></b><i></i></dt> 
<dd>ARM: Enhanced Counter Virtualization</dd> 
<dt><b></b><i>CPU_FEATURE_FGT </i><b></b><i></i></dt> 
<dd>ARM: Fine Grain Traps</dd> 
<dt><b></b><i>CPU_FEATURE_HPMN0 </i><b></b><i></i></dt> 
<dd>ARM: Setting of MDCR_EL2.HPMN to zero</dd> 
<dt><b></b><i>CPU_FEATURE_MPAMV0P1 </i><b></b><i></i></dt> 
<dd>ARM: Memory Partitioning and Monitoring extension version 0.1</dd> 
<dt><b></b><i>CPU_FEATURE_MPAMV1P1 </i><b></b><i></i></dt> 
<dd>ARM: Memory Partitioning and Monitoring extension version 1.1</dd> 
<dt><b></b><i>CPU_FEATURE_MTPMU </i><b></b><i></i></dt> 
<dd>ARM: Multi-threaded PMU extensions</dd> 
<dt><b></b><i>CPU_FEATURE_PAUTH2 </i><b></b><i></i></dt> 
<dd>ARM: Enhancements to pointer authentication</dd> 
<dt><b></b><i>CPU_FEATURE_TWED </i><b></b><i></i></dt> 
<dd>ARM: Delayed Trapping of WFE</dd> 
<dt><b></b><i>CPU_FEATURE_AFP </i><b></b><i></i></dt> 
<dd>ARM: Alternate floating-point behavior</dd> 
<dt><b></b><i>CPU_FEATURE_EBF16 </i><b></b><i></i></dt> 
<dd>ARM: AArch64 Extended BFloat16 behaviors</dd> 
<dt><b></b><i>CPU_FEATURE_HCX </i><b></b><i></i></dt> 
<dd>ARM: Support for the HCRX_EL2 register</dd> 
<dt><b></b><i>CPU_FEATURE_LPA2 </i><b></b><i></i></dt> 
<dd>ARM: Larger physical address for 4KB and 16KB translation granules</dd> 
<dt><b></b><i>CPU_FEATURE_LS64 </i><b></b><i></i></dt> 
<dd>ARM: Support for 64-byte loads and stores without status</dd> 
<dt><b></b><i>CPU_FEATURE_LS64_ACCDATA </i><b></b><i></i></dt> 
<dd>ARM: Support for 64-byte EL0 stores with status</dd> 
<dt><b></b><i>CPU_FEATURE_LS64_V </i><b></b><i></i></dt> 
<dd>ARM: Support for 64-byte stores with status</dd> 
<dt><b></b><i>CPU_FEATURE_MTE3 </i><b></b><i></i></dt> 
<dd>ARM: MTE Asymmetric Fault Handling</dd> 
<dt><b></b><i>CPU_FEATURE_MTE_ASYM_FAULT </i><b></b><i></i></dt> 
<dd>ARM: Memory tagging asymmetric faults</dd> 
<dt><b></b><i>CPU_FEATURE_PAN3 </i><b></b><i></i></dt> 
<dd>ARM: Support for SCTLR_ELx.EPAN</dd> 
<dt><b></b><i>CPU_FEATURE_PMUV3P7 </i><b></b><i></i></dt> 
<dd>ARM: Armv8.7 PMU extensions</dd> 
<dt><b></b><i>CPU_FEATURE_RPRES </i><b></b><i></i></dt> 
<dd>ARM: Increased precision of FRECPE and FRSQRTE</dd> 
<dt><b></b><i>CPU_FEATURE_SPEV1P2 </i><b></b><i></i></dt> 
<dd>ARM: Statistical Profiling Extensions version 1.2</dd> 
<dt><b></b><i>CPU_FEATURE_WFXT </i><b></b><i></i></dt> 
<dd>ARM: WFE and WFI instructions with timeout</dd> 
<dt><b></b><i>CPU_FEATURE_XS </i><b></b><i></i></dt> 
<dd>ARM: XS attribute</dd> 
<dt><b></b><i>CPU_FEATURE_CMOW </i><b></b><i></i></dt> 
<dd>ARM: Control for cache maintenance permission</dd> 
<dt><b></b><i>CPU_FEATURE_DEBUGV8P8 </i><b></b><i></i></dt> 
<dd>ARM: Debug v8.8</dd> 
<dt><b></b><i>CPU_FEATURE_HBC </i><b></b><i></i></dt> 
<dd>ARM: Hinted conditional branches</dd> 
<dt><b></b><i>CPU_FEATURE_MOPS </i><b></b><i></i></dt> 
<dd>ARM: Standardization of memory operations</dd> 
<dt><b></b><i>CPU_FEATURE_NMI </i><b></b><i></i></dt> 
<dd>ARM: Non-maskable Interrupts</dd> 
<dt><b></b><i>CPU_FEATURE_PMUV3P8 </i><b></b><i></i></dt> 
<dd>ARM: Armv8.8 PMU extensions</dd> 
<dt><b></b><i>CPU_FEATURE_SCTLR2 </i><b></b><i></i></dt> 
<dd>ARM: Extension to SCTLR_ELx</dd> 
<dt><b></b><i>CPU_FEATURE_SPEV1P3 </i><b></b><i></i></dt> 
<dd>ARM: Statistical Profiling Extensions version 1.3</dd> 
<dt><b></b><i>CPU_FEATURE_TCR2 </i><b></b><i></i></dt> 
<dd>ARM: Support for TCR2_ELx</dd> 
<dt><b></b><i>CPU_FEATURE_TIDCP1 </i><b></b><i></i></dt> 
<dd>ARM: EL0 use of IMPLEMENTATION DEFINED functionality</dd> 
<dt><b></b><i>CPU_FEATURE_ADERR </i><b></b><i></i></dt> 
<dd>ARM: Asynchronous Device Error Exceptions</dd> 
<dt><b></b><i>CPU_FEATURE_AIE </i><b></b><i></i></dt> 
<dd>ARM: Memory Attribute Index Enhancement</dd> 
<dt><b></b><i>CPU_FEATURE_ANERR </i><b></b><i></i></dt> 
<dd>ARM: Asynchronous Normal Error Exceptions</dd> 
<dt><b></b><i>CPU_FEATURE_ATS1A </i><b></b><i></i></dt> 
<dd>ARM: Address Translation operations that ignore stage 1 permissions</dd> 
<dt><b></b><i>CPU_FEATURE_CLRBHB </i><b></b><i></i></dt> 
<dd>ARM: Support for Clear Branch History instruction</dd> 
<dt><b></b><i>CPU_FEATURE_CSSC </i><b></b><i></i></dt> 
<dd>ARM: Common Short Sequence Compression instructions</dd> 
<dt><b></b><i>CPU_FEATURE_DEBUGV8P9 </i><b></b><i></i></dt> 
<dd>ARM: Debug v8.9</dd> 
<dt><b></b><i>CPU_FEATURE_DOUBLEFAULT2 </i><b></b><i></i></dt> 
<dd>ARM: Double Fault Extension v2</dd> 
<dt><b></b><i>CPU_FEATURE_ECBHB </i><b></b><i></i></dt> 
<dd>ARM: Exploitative control using branch history information</dd> 
<dt><b></b><i>CPU_FEATURE_FGT2 </i><b></b><i></i></dt> 
<dd>ARM: Fine-grained traps 2</dd> 
<dt><b></b><i>CPU_FEATURE_HAFT </i><b></b><i></i></dt> 
<dd>ARM: Hardware managed Access Flag for Table descriptors</dd> 
<dt><b></b><i>CPU_FEATURE_LRCPC3 </i><b></b><i></i></dt> 
<dd>ARM: Load-Acquire RCpc instructions version 3</dd> 
<dt><b></b><i>CPU_FEATURE_MTE4 </i><b></b><i></i></dt> 
<dd>ARM: Enhanced Memory Tagging Extension</dd> 
<dt><b></b><i>CPU_FEATURE_MTE_ASYNC </i><b></b><i></i></dt> 
<dd>ARM: Asynchronous reporting of Tag Check Fault</dd> 
<dt><b></b><i>CPU_FEATURE_MTE_CANONICAL_TAGS </i><b></b><i></i></dt> 
<dd>ARM: Canonical Tag checking for Untagged memory</dd> 
<dt><b></b><i>CPU_FEATURE_MTE_NO_ADDRESS_TAGS </i><b></b><i></i></dt> 
<dd>ARM: Memory tagging with Address tagging disabled</dd> 
<dt><b></b><i>CPU_FEATURE_MTE_PERM </i><b></b><i></i></dt> 
<dd>ARM: Allocation tag access permission</dd> 
<dt><b></b><i>CPU_FEATURE_MTE_STORE_ONLY </i><b></b><i></i></dt> 
<dd>ARM: Store-only Tag Checking</dd> 
<dt><b></b><i>CPU_FEATURE_MTE_TAGGED_FAR </i><b></b><i></i></dt> 
<dd>ARM: FAR_ELx on a Tag Check Fault</dd> 
<dt><b></b><i>CPU_FEATURE_PFAR </i><b></b><i></i></dt> 
<dd>ARM: Physical Fault Address Register Extension</dd> 
<dt><b></b><i>CPU_FEATURE_PMUV3_ICNTR </i><b></b><i></i></dt> 
<dd>ARM: Fixed-function instruction counter</dd> 
<dt><b></b><i>CPU_FEATURE_PMUV3_SS </i><b></b><i></i></dt> 
<dd>ARM: PMU Snapshot extension</dd> 
<dt><b></b><i>CPU_FEATURE_PMUV3P9 </i><b></b><i></i></dt> 
<dd>ARM: Armv8.9 PMU extensions</dd> 
<dt><b></b><i>CPU_FEATURE_PRFMSLC </i><b></b><i></i></dt> 
<dd>ARM: SLC target support for PRFM instructions</dd> 
<dt><b></b><i>CPU_FEATURE_RASV2 </i><b></b><i></i></dt> 
<dd>ARM: RAS Extension v2</dd> 
<dt><b></b><i>CPU_FEATURE_RPRFM </i><b></b><i></i></dt> 
<dd>ARM: Support for Range Prefetch Memory instruction</dd> 
<dt><b></b><i>CPU_FEATURE_S1PIE </i><b></b><i></i></dt> 
<dd>ARM: Stage 1 permission indirections</dd> 
<dt><b></b><i>CPU_FEATURE_S1POE </i><b></b><i></i></dt> 
<dd>ARM: Stage 1 permission overlays</dd> 
<dt><b></b><i>CPU_FEATURE_S2PIE </i><b></b><i></i></dt> 
<dd>ARM: Stage 2 permission indirections</dd> 
<dt><b></b><i>CPU_FEATURE_S2POE </i><b></b><i></i></dt> 
<dd>ARM: Stage 2 permission overlays</dd> 
<dt><b></b><i>CPU_FEATURE_SPECRES2 </i><b></b><i></i></dt> 
<dd>ARM: Enhanced speculation restriction instructions</dd> 
<dt><b></b><i>CPU_FEATURE_SPE_DPFZS </i><b></b><i></i></dt> 
<dd>ARM: Disable Cycle Counter on SPE Freeze</dd> 
<dt><b></b><i>CPU_FEATURE_SPEV1P4 </i><b></b><i></i></dt> 
<dd>ARM: Statistical Profiling Extension version 1.4</dd> 
<dt><b></b><i>CPU_FEATURE_SPMU </i><b></b><i></i></dt> 
<dd>ARM: System Performance Monitors Extension</dd> 
<dt><b></b><i>CPU_FEATURE_THE </i><b></b><i></i></dt> 
<dd>ARM: Translation Hardening Extension</dd> 
<dt><b></b><i>CPU_FEATURE_SVE2 </i><b></b><i></i></dt> 
<dd>ARM: Scalable Vector Extension version 2</dd> 
<dt><b></b><i>CPU_FEATURE_SVE_AES </i><b></b><i></i></dt> 
<dd>ARM: Scalable Vector AES instructions</dd> 
<dt><b></b><i>CPU_FEATURE_SVE_BITPERM </i><b></b><i></i></dt> 
<dd>ARM: Scalable Vector Bit Permutes instructions</dd> 
<dt><b></b><i>CPU_FEATURE_SVE_PMULL128 </i><b></b><i></i></dt> 
<dd>ARM: SVE single-vector Advanced Encryption Standard and 128-bit polynomial multiply long instructions</dd> 
<dt><b></b><i>CPU_FEATURE_SVE_SHA3 </i><b></b><i></i></dt> 
<dd>ARM: Scalable Vector SHA3 instructions</dd> 
<dt><b></b><i>CPU_FEATURE_SVE_SM4 </i><b></b><i></i></dt> 
<dd>ARM: Scalable Vector SM4 instructions</dd> 
<dt><b></b><i>CPU_FEATURE_TME </i><b></b><i></i></dt> 
<dd>ARM: Transactional Memory Extension</dd> 
<dt><b></b><i>CPU_FEATURE_TRBE </i><b></b><i></i></dt> 
<dd>ARM: Trace Buffer Extension</dd> 
<dt><b></b><i>CPU_FEATURE_BRBE </i><b></b><i></i></dt> 
<dd>ARM: Branch Record Buffer Extension</dd> 
<dt><b></b><i>CPU_FEATURE_RME </i><b></b><i></i></dt> 
<dd>ARM: Realm Management Extension</dd> 
<dt><b></b><i>CPU_FEATURE_SME </i><b></b><i></i></dt> 
<dd>ARM: Scalable Matrix Extension</dd> 
<dt><b></b><i>CPU_FEATURE_SME_F64F64 </i><b></b><i></i></dt> 
<dd>ARM: Double-precision floating-point outer product instructions</dd> 
<dt><b></b><i>CPU_FEATURE_SME_FA64 </i><b></b><i></i></dt> 
<dd>ARM: Full A64 instruction set support in Streaming SVE mode</dd> 
<dt><b></b><i>CPU_FEATURE_SME_I16I64 </i><b></b><i></i></dt> 
<dd>ARM: 16-bit to 64-bit integer widening outer product instructions</dd> 
<dt><b></b><i>CPU_FEATURE_BRBEV1P1 </i><b></b><i></i></dt> 
<dd>ARM: Branch Record Buffer Extension version 1.1</dd> 
<dt><b></b><i>CPU_FEATURE_MEC </i><b></b><i></i></dt> 
<dd>ARM: Memory Encryption Contexts</dd> 
<dt><b></b><i>CPU_FEATURE_SME2 </i><b></b><i></i></dt> 
<dd>ARM: Scalable Matrix Extensions version 2</dd> 
<dt><b></b><i>CPU_FEATURE_ABLE </i><b></b><i></i></dt> 
<dd>ARM: Address Breakpoint Linking Extension</dd> 
<dt><b></b><i>CPU_FEATURE_BWE </i><b></b><i></i></dt> 
<dd>ARM: Breakpoint and watchpoint enhancements</dd> 
<dt><b></b><i>CPU_FEATURE_D128 </i><b></b><i></i></dt> 
<dd>ARM: 128-bit Translation Tables, 56 bit PA</dd> 
<dt><b></b><i>CPU_FEATURE_EBEP </i><b></b><i></i></dt> 
<dd>ARM: Exception-based Event Profiling</dd> 
<dt><b></b><i>CPU_FEATURE_GCS </i><b></b><i></i></dt> 
<dd>ARM: Guarded Control Stack Extension</dd> 
<dt><b></b><i>CPU_FEATURE_ITE </i><b></b><i></i></dt> 
<dd>ARM: Instrumentation Trace Extension</dd> 
<dt><b></b><i>CPU_FEATURE_LSE128 </i><b></b><i></i></dt> 
<dd>ARM: 128-bit Atomics</dd> 
<dt><b></b><i>CPU_FEATURE_LVA3 </i><b></b><i></i></dt> 
<dd>ARM: 56-bit VA</dd> 
<dt><b></b><i>CPU_FEATURE_SEBEP </i><b></b><i></i></dt> 
<dd>ARM: Synchronous Exception-based Event Profiling</dd> 
<dt><b></b><i>CPU_FEATURE_SME2P1 </i><b></b><i></i></dt> 
<dd>ARM: Scalable Matrix Extension version 2.1</dd> 
<dt><b></b><i>CPU_FEATURE_SME_F16F16 </i><b></b><i></i></dt> 
<dd>ARM: Non-widening half-precision FP16 to FP16 arithmetic for SME2</dd> 
<dt><b></b><i>CPU_FEATURE_SVE2P1 </i><b></b><i></i></dt> 
<dd>ARM: Scalable Vector Extensions version 2.1</dd> 
<dt><b></b><i>CPU_FEATURE_SVE_B16B16 </i><b></b><i></i></dt> 
<dd>ARM: Non-widening BFloat16 to BFloat16 arithmetic for SVE2 and SME2</dd> 
<dt><b></b><i>CPU_FEATURE_SYSINSTR128 </i><b></b><i></i></dt> 
<dd>ARM: 128-bit System instructions</dd> 
<dt><b></b><i>CPU_FEATURE_SYSREG128 </i><b></b><i></i></dt> 
<dd>ARM: 128-bit System registers</dd> 
<dt><b></b><i>CPU_FEATURE_TRBE_EXT </i><b></b><i></i></dt> 
<dd>ARM: Trace Buffer external mode</dd> 
<dt><b></b><i>CPU_FEATURE_ASID2 </i><b></b><i></i></dt> 
<dd>ARM: Support for concurrent use of two ASIDs</dd> 
<dt><b></b><i>CPU_FEATURE_BWE2 </i><b></b><i></i></dt> 
<dd>ARM: Breakpoint and watchpoint enhancements 2</dd> 
<dt><b></b><i>CPU_FEATURE_CPA </i><b></b><i></i></dt> 
<dd>ARM: Instruction-only Checked Pointer Arithmetic</dd> 
<dt><b></b><i>CPU_FEATURE_CPA2 </i><b></b><i></i></dt> 
<dd>ARM: Checked Pointer Arithmetic</dd> 
<dt><b></b><i>CPU_FEATURE_E2H0 </i><b></b><i></i></dt> 
<dd>ARM: Programming of HCR_EL2.E2H.</dd> 
<dt><b></b><i>CPU_FEATURE_E3DSE </i><b></b><i></i></dt> 
<dd>ARM: Delegated SError exception injection</dd> 
<dt><b></b><i>CPU_FEATURE_ETS3 </i><b></b><i></i></dt> 
<dd>ARM: Enhanced Translation Synchronization</dd> 
<dt><b></b><i>CPU_FEATURE_FAMINMAX </i><b></b><i></i></dt> 
<dd>ARM: Floating-point maximum and minimum absolute value instructions</dd> 
<dt><b></b><i>CPU_FEATURE_FGWTE3 </i><b></b><i></i></dt> 
<dd>ARM: Fine-Grained Write Trap EL3</dd> 
<dt><b></b><i>CPU_FEATURE_FP8 </i><b></b><i></i></dt> 
<dd>ARM: FP8 convert instructions</dd> 
<dt><b></b><i>CPU_FEATURE_FP8DOT2 </i><b></b><i></i></dt> 
<dd>ARM: FP8 2-way dot product to half-precision instructions</dd> 
<dt><b></b><i>CPU_FEATURE_FP8DOT4 </i><b></b><i></i></dt> 
<dd>ARM: FP8 4-way dot product to single-precision instructions</dd> 
<dt><b></b><i>CPU_FEATURE_FP8FMA </i><b></b><i></i></dt> 
<dd>ARM: FP8 multiply-accumulate to half-precision and single-precision instructions</dd> 
<dt><b></b><i>CPU_FEATURE_FPMR </i><b></b><i></i></dt> 
<dd>ARM: Floating-point Mode Register</dd> 
<dt><b></b><i>CPU_FEATURE_HACDBS </i><b></b><i></i></dt> 
<dd>ARM: Hardware accelerator for cleaning Dirty state</dd> 
<dt><b></b><i>CPU_FEATURE_HDBSS </i><b></b><i></i></dt> 
<dd>ARM: Hardware Dirty state tracking structure</dd> 
<dt><b></b><i>CPU_FEATURE_LUT </i><b></b><i></i></dt> 
<dd>ARM: Lookup table instructions with 2-bit and 4-bit indices</dd> 
<dt><b></b><i>CPU_FEATURE_PAUTH_LR </i><b></b><i></i></dt> 
<dd>ARM: Pointer authentication instructions that allow signing of LR using SP and PC as diversifiers</dd> 
<dt><b></b><i>CPU_FEATURE_RME_GPC2 </i><b></b><i></i></dt> 
<dd>ARM: RME Granule Protection Check 2 Extension</dd> 
<dt><b></b><i>CPU_FEATURE_SME_F8F16 </i><b></b><i></i></dt> 
<dd>ARM: SME2 ZA-targeting FP8 multiply-accumulate, dot product, and outer product to half-precision instructions</dd> 
<dt><b></b><i>CPU_FEATURE_SME_F8F32 </i><b></b><i></i></dt> 
<dd>ARM: SME2 ZA-targeting FP8 multiply-accumulate, dot product, and outer product to single-precision instructions</dd> 
<dt><b></b><i>CPU_FEATURE_SME_LUTV2 </i><b></b><i></i></dt> 
<dd>ARM: Lookup table instructions with 4-bit indices and 8-bit elements</dd> 
<dt><b></b><i>CPU_FEATURE_SPMU2 </i><b></b><i></i></dt> 
<dd>ARM: System Performance Monitors Extension version 2</dd> 
<dt><b></b><i>CPU_FEATURE_SSVE_FP8DOT2 </i><b></b><i></i></dt> 
<dd>ARM: SVE FP8 2-way dot product to half-precision instructions in Streaming SVE mode</dd> 
<dt><b></b><i>CPU_FEATURE_SSVE_FP8DOT4 </i><b></b><i></i></dt> 
<dd>ARM: SVE2 FP8 4-way dot product to single-precision instructions in Streaming SVE mode</dd> 
<dt><b></b><i>CPU_FEATURE_SSVE_FP8FMA </i><b></b><i></i></dt> 
<dd>ARM: SVE2 FP8 multiply-accumulate to half-precision and single-precision instructions in Streaming SVE mode</dd> 
<dt><b></b><i>CPU_FEATURE_STEP2 </i><b></b><i></i></dt> 
<dd>ARM: Enhanced Software Step Extension</dd> 
<dt><b></b><i>CPU_FEATURE_TLBIW </i><b></b><i></i></dt> 
<dd>ARM: TLBI VMALL for Dirty state</dd>
</dl> <h3>enum <b>cpu_hint_t</b></h3>
<p>CPU detection hints identifiers. Usage: similar to the flags usage</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b></b><i>CPU_HINT_SSE_SIZE_AUTH </i><b></b><i></i></dt> 
<dd>SSE unit size is authoritative (not only a Family/Model guesswork, but based on an actual CPUID bit)</dd>
</dl> <h3>enum <b>cpu_msrinfo_request_t</b></h3>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b></b><i>INFO_MPERF </i><b></b><i></i></dt> 
<dd>Maximum performance frequency clock. This is a counter, which increments as a proportion of the actual processor speed.</dd> 
<dt><b></b><i>INFO_APERF </i><b></b><i></i></dt> 
<dd>Actual performance frequency clock. This accumulates the core clock counts when the core is active.</dd> 
<dt><b></b><i>INFO_MIN_MULTIPLIER </i><b></b><i></i></dt> 
<dd>Minimum CPU:FSB ratio for this CPU, multiplied by 100.</dd> 
<dt><b></b><i>INFO_CUR_MULTIPLIER </i><b></b><i></i></dt> 
<dd>Current CPU:FSB ratio, multiplied by 100. e.g., a CPU:FSB value of 18.5 reads as '1850'.</dd> 
<dt><b></b><i>INFO_MAX_MULTIPLIER </i><b></b><i></i></dt> 
<dd>Maximum CPU:FSB ratio for this CPU, multiplied by 100.</dd> 
<dt><b></b><i>INFO_TEMPERATURE </i><b></b><i></i></dt> 
<dd>The current core temperature in Celsius.</dd> 
<dt><b></b><i>INFO_THROTTLING </i><b></b><i></i></dt> 
<dd>1 if the current logical processor is throttling. 0 if it is running normally.</dd> 
<dt><b></b><i>INFO_VOLTAGE </i><b></b><i></i></dt> 
<dd>The current core voltage in Volt, multiplied by 100.</dd> 
<dt><b></b><i>INFO_BCLK </i><b></b><i></i></dt> 
<dd>See <b>INFO_BUS_CLOCK</b>.</dd> 
<dt><b></b><i>INFO_BUS_CLOCK </i><b></b><i></i></dt> 
<dd>The main bus clock in MHz, e.g., FSB/QPI/DMI/HT base clock, multiplied by 100.</dd>
</dl> <h3>enum <b>cpu_purpose_t</b></h3>
<p>CPU purpose.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b></b><i>PURPOSE_GENERAL </i><b></b><i></i></dt> 
<dd>general purpose CPU</dd> 
<dt><b></b><i>PURPOSE_PERFORMANCE </i><b></b><i></i></dt> 
<dd>performance CPU</dd> 
<dt><b></b><i>PURPOSE_EFFICIENCY </i><b></b><i></i></dt> 
<dd>efficiency CPU</dd> 
<dt><b></b><i>PURPOSE_LP_EFFICIENCY </i><b></b><i></i></dt> 
<dd>low-power efficiency CPU</dd> 
<dt><b></b><i>PURPOSE_U_PERFORMANCE </i><b></b><i></i></dt> 
<dd>ultimate performance CPU</dd> 
<dt><b></b><i>NUM_CPU_PURPOSES </i><b></b><i></i></dt> 
<dd>Valid CPU purpose ids: 0..NUM_CPU_PURPOSES - 1</dd>
</dl> <h3>enum <b>cpu_sgx_feature_t</b></h3>
<p>SGX features flags.</p>
<p><b>See also</b></p>
<p><b>cpu_sgx_t</b></p>
<p>Usage:</p>

<pre>...
struct cpu_raw_data_t raw;
struct cpu_id_t id;
if (cpuid_get_raw_data(&amp;raw) == 0 &amp;&amp; cpu_identify(&amp;raw, &amp;id) == 0 &amp;&amp; id.sgx.present) {
    if (id.sgx.flags[INTEL_SGX1])
        // The CPU has SGX1 instructions support...
        ...
    } else {
        // no SGX
    }
} else {
  // processor cannot be determined.
}
</pre>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b></b><i>INTEL_SGX1 </i><b></b><i></i></dt> 
<dd>SGX1 instructions support</dd> 
<dt><b></b><i>INTEL_SGX2 </i><b></b><i></i></dt> 
<dd>SGX2 instructions support</dd>
</dl> <h3>enum <b>cpu_vendor_t</b></h3>
<p>CPU vendor, as guessed from the Vendor String.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b></b><i>VENDOR_INTEL </i><b></b><i></i></dt> 
<dd>Intel CPU</dd> 
<dt><b></b><i>VENDOR_AMD </i><b></b><i></i></dt> 
<dd>AMD CPU</dd> 
<dt><b></b><i>VENDOR_CYRIX </i><b></b><i></i></dt> 
<dd>Cyrix CPU</dd> 
<dt><b></b><i>VENDOR_NEXGEN </i><b></b><i></i></dt> 
<dd>NexGen CPU</dd> 
<dt><b></b><i>VENDOR_TRANSMETA </i><b></b><i></i></dt> 
<dd>Transmeta CPU</dd> 
<dt><b></b><i>VENDOR_UMC </i><b></b><i></i></dt> 
<dd>x86 CPU by UMC</dd> 
<dt><b></b><i>VENDOR_CENTAUR </i><b></b><i></i></dt> 
<dd>x86 CPU by IDT</dd> 
<dt><b></b><i>VENDOR_RISE </i><b></b><i></i></dt> 
<dd>x86 CPU by Rise Technology</dd> 
<dt><b></b><i>VENDOR_SIS </i><b></b><i></i></dt> 
<dd>x86 CPU by SiS</dd> 
<dt><b></b><i>VENDOR_NSC </i><b></b><i></i></dt> 
<dd>x86 CPU by National Semiconductor</dd> 
<dt><b></b><i>VENDOR_HYGON </i><b></b><i></i></dt> 
<dd>Hygon CPU</dd> 
<dt><b></b><i>VENDOR_ARM </i><b></b><i></i></dt> 
<dd>ARM CPU</dd> 
<dt><b></b><i>VENDOR_BROADCOM </i><b></b><i></i></dt> 
<dd>Broadcom Corporation CPU</dd> 
<dt><b></b><i>VENDOR_CAVIUM </i><b></b><i></i></dt> 
<dd>Cavium Inc. CPU</dd> 
<dt><b></b><i>VENDOR_DEC </i><b></b><i></i></dt> 
<dd>Digital Equipment Corporation CPU</dd> 
<dt><b></b><i>VENDOR_FUJITSU </i><b></b><i></i></dt> 
<dd>Fujitsu Ltd. CPU</dd> 
<dt><b></b><i>VENDOR_HISILICON </i><b></b><i></i></dt> 
<dd>HiSilicon Technology Co., Ltd. CPU</dd> 
<dt><b></b><i>VENDOR_INFINEON </i><b></b><i></i></dt> 
<dd>Infineon Technologies AG CPU</dd> 
<dt><b></b><i>VENDOR_FREESCALE </i><b></b><i></i></dt> 
<dd>Motorola or Freescale Semiconductor Inc. CPU</dd> 
<dt><b></b><i>VENDOR_NVIDIA </i><b></b><i></i></dt> 
<dd>NVIDIA Corporation CPU</dd> 
<dt><b></b><i>VENDOR_APM </i><b></b><i></i></dt> 
<dd>Applied Micro Circuits Corporation CPU</dd> 
<dt><b></b><i>VENDOR_QUALCOMM </i><b></b><i></i></dt> 
<dd>Qualcomm Inc. CPU</dd> 
<dt><b></b><i>VENDOR_SAMSUNG </i><b></b><i></i></dt> 
<dd>Samsung Group CPU</dd> 
<dt><b></b><i>VENDOR_MARVELL </i><b></b><i></i></dt> 
<dd>Marvell International Ltd. CPU</dd> 
<dt><b></b><i>VENDOR_APPLE </i><b></b><i></i></dt> 
<dd>Apple Inc. CPU</dd> 
<dt><b></b><i>VENDOR_FARADAY </i><b></b><i></i></dt> 
<dd>Faraday Technology CPU</dd> 
<dt><b></b><i>VENDOR_MICROSOFT </i><b></b><i></i></dt> 
<dd>Microsoft Corporation CPU</dd> 
<dt><b></b><i>VENDOR_PHYTIUM </i><b></b><i></i></dt> 
<dd>Phytium Technology Co., Ltd CPU</dd> 
<dt><b></b><i>VENDOR_AMPERE </i><b></b><i></i></dt> 
<dd>Ampere Computing CPU</dd> 
<dt><b></b><i>NUM_CPU_VENDORS </i><b></b><i></i></dt> 
<dd>Valid CPU vendor ids: 0..NUM_CPU_VENDORS - 1</dd>
</dl> <h3>enum <b>hypervisor_vendor_t</b></h3>
<p>Hypervisor vendor, as guessed from the CPU_FEATURE_HYPERVISOR flag.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b></b><i>HYPERVISOR_NONE </i><b></b><i></i></dt> 
<dd>no hypervisor</dd> 
<dt><b></b><i>HYPERVISOR_BHYVE </i><b></b><i></i></dt> 
<dd>FreeBSD bhyve hypervisor</dd> 
<dt><b></b><i>HYPERVISOR_HYPERV </i><b></b><i></i></dt> 
<dd>Microsoft Hyper-V or Windows Virtual PC hypervisor</dd> 
<dt><b></b><i>HYPERVISOR_KVM </i><b></b><i></i></dt> 
<dd>KVM hypervisor</dd> 
<dt><b></b><i>HYPERVISOR_PARALLELS </i><b></b><i></i></dt> 
<dd>Parallels hypervisor</dd> 
<dt><b></b><i>HYPERVISOR_QEMU </i><b></b><i></i></dt> 
<dd>QEMU hypervisor</dd> 
<dt><b></b><i>HYPERVISOR_VIRTUALBOX </i><b></b><i></i></dt> 
<dd>VirtualBox hypervisor</dd> 
<dt><b></b><i>HYPERVISOR_VMWARE </i><b></b><i></i></dt> 
<dd>VMware hypervisor</dd> 
<dt><b></b><i>HYPERVISOR_XEN </i><b></b><i></i></dt> 
<dd>Xen hypervisor</dd> 
<dt><b></b><i>NUM_HYPERVISOR_VENDORS </i><b></b><i></i></dt> 
<dd>Valid hypervisor vendor ids: 0..NUM_HYPERVISOR_VENDORS - 1</dd>
</dl> <h2>Function Documentation</h2> <h3>char * affinity_mask_str (<b>cpu_affinity_mask_t</b> * affinity_mask)</h3>
<p>Returns textual representation of a CPU affinity mask.</p>
<p><b>Parameters</b></p>
<p><i>affinity_mask</i> - the affinity mask (in hexadecimal), whose textual representation is wanted.</p>
<p><b>Note</b></p>
<p>This function is not thread-safe</p>
<p><b>Returns</b></p>
<p>a string like '0000FFFF', '00FF0000', etc.</p> <h3>char * affinity_mask_str_r (<b>cpu_affinity_mask_t</b> * affinity_mask, char * buffer, uint32_t buffer_len)</h3>
<p>Returns textual representation of a CPU affinity mask (thread-safe)</p>
<p><b>Parameters</b></p>
<p><i>affinity_mask</i> - Input - the affinity mask (in hexadecimal), whose textual representation is wanted.
<br/>
<i>buffer</i> - Output - an allocated string where to store the textual representation, like '0000FFFF', '00FF0000', etc.
<br/>
<i>buffer_len</i> - Input - the size of buffer.</p>
<p><b>Returns</b></p>
<p>a pointer on buffer</p> <h3>const char * cpu_architecture_str (<b>cpu_architecture_t</b> architecture)</h3>
<p>Returns the short textual representation of a CPU architecture.</p>
<p><b>Parameters</b></p>
<p><i>architecture</i> - the architecture, whose textual representation is wanted.</p>
<p><b>Returns</b></p>
<p>a constant string like 'x86', 'ARM', etc.</p> <h3>int cpu_clock (void)</h3>
<p>Get the CPU clock frequency (all-in-one method) This is an all-in-one method for getting the CPU clock frequency. It tries to use the OS for that. If the OS doesn't have this info, it uses cpu_clock_measure with 200ms time interval and quadruple checking.</p>
<p><b>Returns</b></p>
<p>the CPU clock frequency in MHz. If every possible method fails, the result is -1.</p> <h3>int cpu_clock_by_ic (int millis, int runs)</h3>
<p>Measure the CPU clock frequency using instruction-counting.</p>
<p><b>Parameters</b></p>
<p><i>millis</i> - how much time to allocate for each run, in milliseconds
<br/>
<i>runs</i> - how many runs to perform</p>
<p>The function performs a busy-wait cycle using a known number of 'heavy' (SSE) instructions. These instructions run at (more or less guaranteed) 1 IPC rate, so by running a busy loop for a fixed amount of time, and measuring the amount of instructions done, the CPU clock is accurately measured.</p>
<p>Of course, this function is still affected by the power-saving schemes, so the warnings as of <b>cpu_clock_measure()</b> still apply. However, this function is immune to problems with detection, related to the Intel Nehalem's 'Turbo' mode, where the internal clock is raised, but the RDTSC rate is unaffected.</p>
<p>The function will run for about (millis * runs) milliseconds. You can make only a single busy-wait run (runs == 1); however, this can be affected by task scheduling (which will break the counting), so allowing more than one run is recommended. As run length is not imperative for accurate readings (e.g., 50ms is sufficient), you can afford a lot of short runs, e.g. 10 runs of 50ms or 20 runs of 25ms.</p>
<p>Recommended values - millis = 50, runs = 4. For more robustness, increase the number of runs.</p>
<p>NOTE: on Bulldozer and later CPUs, the busy-wait cycle runs at 1.4 IPC, thus the results are skewed. This is corrected internally by dividing the resulting value by 1.4. However, this only occurs if the thread is executed on a single CMT module - if there are other threads competing for resources, the results are unpredictable. Make sure you run <b>cpu_clock_by_ic()</b> on a CPU that is free from competing threads, or if there are such threads, they shouldn't exceed the number of modules. On a Bulldozer X8, that means 4 threads.</p>
<p><b>Returns</b></p>
<p>the CPU clock frequency in MHz (within some measurement error margin). If SSE is not supported, the result is -1. If the input parameters are incorrect, or some other internal fault is detected, the result is -2.</p> <h3>int cpu_clock_by_mark (struct <b>cpu_mark_t</b> * mark)</h3>
<p>Calculates the CPU clock.</p>
<p><b>Parameters</b></p>
<p><i>mark</i> - pointer to a <b>cpu_mark_t</b> structure, which has been initialized with cpu_tsc_mark and later `stopped' with cpu_tsc_unmark.</p>
<p><b>Note</b></p>
<p>For reliable results, the marked time interval should be at least about 10 ms.</p>
<p><b>Returns</b></p>
<p>the CPU clock frequency, in MHz. Due to measurement error, it will differ from the true value in a few least-significant bits. Accuracy depends on the timing interval - the more, the better. If the timing interval is insufficient, the result is -1. Also, see the comment on cpu_clock_measure for additional issues and pitfalls in using RDTSC for CPU frequency measurements.</p> <h3>int cpu_clock_by_os (void)</h3>
<p>Returns the CPU clock, as reported by the OS. This function uses OS-specific functions to obtain the CPU clock. It may differ from the true clock for several reasons:</p>

<p>i) The CPU might be in some power saving state, while the OS reports its full-power frequency, or vice-versa. <br/> ii) In some cases you can raise or lower the CPU frequency with overclocking utilities and the OS will not notice.</p>
<p><b>Returns</b></p>
<p>the CPU clock frequency in MHz. If the OS is not (yet) supported or lacks the necessary reporting machinery, the return value is -1</p> <h3>int cpu_clock_by_tsc (struct <b>cpu_raw_data_t</b> * raw)</h3>
<p>Measure the CPU clock frequency using TSC frequency from CPUID.</p>
<p><b>Parameters</b></p>
<p><i>raw</i> - Optional input - a pointer to the raw CPUID data, which is obtained either by cpuid_get_raw_data or cpuid_deserialize_raw_data. Can also be NULL, in which case the functions calls cpuid_get_raw_data itself.</p>
<p>The function read Time Stamp Counter and Nominal Core Crystal Clock Information Leaf from CPUID. It determines the processor base frequency.</p>
<p>NOTE: only x86 Intel CPUs since Skylake (6th generation of Intel Core processors) are supported. Other vendors do not support this feature.</p>
<p><b>Returns</b></p>
<p>the CPU clock frequency in MHz. If TSC frequency is not supported, the result is -1. If the input parameters are incorrect, or some other internal fault is detected, the result is -2.</p> <h3>int cpu_clock_measure (int millis, int quad_check)</h3>
<p>Measure the CPU clock frequency.</p>
<p><b>Parameters</b></p>
<p><i>millis</i> - How much time to waste in the busy-wait cycle. In millisecs. Useful values 10 - 1000
<br/>
<i>quad_check</i> - Do a more thorough measurement if nonzero (see the explanation).</p>
<p>The function performs a busy-wait cycle for the given time and calculates the CPU frequency by the difference of the TSC values. The accuracy of the calculation depends on the length of the busy-wait cycle: more is better, but 100ms should be enough for most purposes.</p>
<p>While this will calculate the CPU frequency correctly in most cases, there are several reasons why it might be incorrect: <br/>
</p>
<p>i) RDTSC doesn't guarantee it will run at the same clock as the CPU. Apparently there aren't CPUs at the moment, but still, there's no guarantee. <br/> ii) The CPU might be in a low-frequency power saving mode, and the CPU might be switched to higher frequency at any time. If this happens during the measurement, the result can be anywhere between the low and high frequencies. Also, if you're interested in the high frequency value only, this function might return the low one instead. <br/> iii) On SMP systems exhibiting TSC drift (see <b>cpu_rdtsc</b>)</p>
<p>the quad_check option will run four consecutive measurements and then return the average of the two most-consistent results. The total runtime of the function will still be `millis' - consider using a bit more time for the timing interval.</p>
<p>Finally, for benchmarking / CPU intensive applications, the best strategy is to use the <b>cpu_tsc_mark()</b> / <b>cpu_tsc_unmark()</b> / <b>cpu_clock_by_mark()</b> method. Begin by mark()-ing about one second after application startup (allowing the power-saving manager to kick in and rise the frequency during that time), then unmark() just before application finishing. The result will most acurately represent at what frequency your app was running.</p>
<p><b>Returns</b></p>
<p>the CPU clock frequency in MHz (within some measurement error margin). If RDTSC is not supported, the result is -1.</p> <h3>void cpu_exec_cpuid (uint32_t eax, uint32_t * regs)</h3>
<p>Executes the CPUID instruction.</p>
<p><b>Parameters</b></p>
<p><i>eax</i> - the value of the EAX register when executing CPUID
<br/>
<i>regs</i> - the results will be stored here. regs[0] = EAX, regs[1] = EBX, ...</p>
<p><b>Note</b></p>
<p>CPUID will be executed with EAX set to the given value and EBX, ECX, EDX set to zero.</p> <h3>void cpu_exec_cpuid_ext (uint32_t * regs)</h3>
<p>Executes the CPUID instruction with the given input registers.</p>
<p><b>Note</b></p>
<p>This is just a bit more generic version of cpu_exec_cpuid - it allows you to control all the registers.</p>
<p><b>Parameters</b></p>
<p><i>regs</i> - Input/output. Prior to executing CPUID, EAX, EBX, ECX and EDX will be set to regs[0], regs[1], regs[2] and regs[3]. After CPUID, this array will contain the results.</p> <h3>const char * cpu_feature_level_str (<b>cpu_feature_level_t</b> level)</h3>
<p>Returns the short textual representation of a CPU feature level.</p>
<p><b>Parameters</b></p>
<p><i>level</i> - the feature level, whose textual representation is wanted.</p>
<p><b>Returns</b></p>
<p>a constant string like 'ARMv8.0-A', 'ARMv9.4-A', etc.</p> <h3>const char * cpu_feature_str (<b>cpu_feature_t</b> feature)</h3>
<p>Returns the short textual representation of a CPU flag.</p>
<p><b>Parameters</b></p>
<p><i>feature</i> - the feature, whose textual representation is wanted.</p>
<p><b>Returns</b></p>
<p>a constant string like 'fpu', 'tsc', 'sse2', etc.</p>
<p><b>Note</b></p>
<p>the names of the returned flags are compatible with those from /proc/cpuinfo in Linux, with the exception of `tm_amd'</p> <h3>int cpu_identify (struct <b>cpu_raw_data_t</b> * raw, struct <b>cpu_id_t</b> * data)</h3>
<p>Identifies the CPU.</p>
<p><b>Parameters</b></p>
<p><i>raw</i> - Input - a pointer to the raw CPUID data, which is obtained either by cpuid_get_raw_data or cpuid_deserialize_raw_data. Can also be NULL, in which case the functions calls cpuid_get_raw_data itself.
<br/>
<i>data</i> - Output - the decoded CPU features/info is written here.</p>
<p><b>Note</b></p>
<p>The function will not fail, even if some of the information cannot be obtained. Even when the CPU is new and thus unknown to libcpuid, some generic info, such as 'AMD K9 family CPU' will be written to data.cpu_codename, and most other things, such as the CPU flags, cache sizes, etc. should be detected correctly anyway. However, the function CAN fail, if the CPU is completely alien to libcpuid.</p><p>While <b>cpu_identify()</b> and <b>cpuid_get_raw_data()</b> are fast for most purposes, running them several thousand times per second can hamper performance significantly. Specifically, avoid writing 'cpu feature <br/> checker' wrapping function, which calls cpu_identify and returns the value of some flag, if that function is going to be called frequently.</p> <p><b>Returns</b></p>
<p>zero if successful, and some negative number on error. The error message can be obtained by calling <b>cpuid_error</b>.</p>
<p><b>See also</b></p>
<p><b>cpu_error_t</b></p> <h3>int cpu_identify_all (struct <b>cpu_raw_data_array_t</b> * raw_array, struct <b>system_id_t</b> * system)</h3>
<p>Identifies all the CPUs.</p>
<p><b>Parameters</b></p>
<p><i>raw_array</i> - Input - a pointer to the array of raw CPUID data, which is obtained either by cpuid_get_all_raw_data or cpuid_deserialize_all_raw_data. Can also be NULL, in which case the functions calls cpuid_get_all_raw_data itself.
<br/>
<i>system</i> - Output - the decoded CPU features/info is written here for each CPU type.</p>
<p><b>Note</b></p>
<p>The function is similar to cpu_identify. Refer to cpu_identify notes.</p><p>As the memory is dynamically allocated, be sure to call <b>cpuid_free_raw_data_array()</b> and <b>cpuid_free_system_id()</b> after you're done with the data</p> <p><b>Returns</b></p>
<p>zero if successful, and some negative number on error. The error message can be obtained by calling <b>cpuid_error</b>.</p>
<p><b>See also</b></p>
<p><b>cpu_error_t</b></p> <h3>int cpu_msr_driver_close (struct msr_driver_t * handle)</h3>
<p>Closes an open MSR driver. This function unloads the MSR driver opened by cpu_msr_driver_open and frees any resources associated with it.</p>
<p><b>Parameters</b></p>
<p><i>handle</i> - a handle to the MSR reader driver, as created by cpu_msr_driver_open</p>
<p><b>Returns</b></p>
<p>zero if successful, and some negative number on error. The error message can be obtained by calling <b>cpuid_error</b>.</p>
<p><b>See also</b></p>
<p><b>cpu_error_t</b></p> <h3>struct msr_driver_t * cpu_msr_driver_open (void)</h3>
<p>Starts/opens a driver, needed to read MSRs (Model Specific Registers) On systems that support it, this function will create a temporary system driver, that has privileges to execute the RDMSR instruction. After the driver is created, you can read MSRs by calling <b>cpu_rdmsr</b></p>
<p><b>Returns</b></p>
<p>a handle to the driver on success, and NULL on error. The error message can be obtained by calling <b>cpuid_error</b>.</p>
<p><b>See also</b></p>
<p><b>cpu_error_t</b></p> <h3>struct msr_driver_t * cpu_msr_driver_open_core (unsigned core_num)</h3>
<p>Similar to <b>cpu_msr_driver_open</b>, but accept one parameter. This function works on certain operating systems (GNU/Linux, FreeBSD)</p>
<p><b>Parameters</b></p>
<p><i>core_num</i> specify the core number for MSR. The first core number is 0. The last core number is <b>cpuid_get_total_cpus</b> - 1.</p>
<p><b>Returns</b></p>
<p>a handle to the driver on success, and NULL on error. The error message can be obtained by calling <b>cpuid_error</b>.</p>
<p><b>See also</b></p>
<p><b>cpu_error_t</b></p> <h3>int cpu_msrinfo (struct msr_driver_t * handle, <b>cpu_msrinfo_request_t</b> which)</h3>
<p>Reads extended CPU information from Model-Specific Registers.</p>
<p><b>Parameters</b></p>
<p><i>handle</i> - a handle to an open MSR driver,</p>
<p><b>See also</b></p>
<p><b>cpu_msr_driver_open</b></p>
<p><b>Parameters</b></p>
<p><i>which</i> - which info field should be returned. A list of available information entities is listed in the cpu_msrinfo_request_t enum.</p>
<p><b>Return values</b></p>
<p><i>-</i> if the requested information is available for the current processor model, the respective value is returned. if no information is available, or the CPU doesn't support the query, the special value CPU_INVALID_VALUE is returned</p>
<p><b>Note</b></p>
<p>This function is not MT-safe. If you intend to call it from multiple threads, guard it through a mutex or a similar primitive.</p> <h3>const char * cpu_purpose_str (<b>cpu_purpose_t</b> purpose)</h3>
<p>Returns the short textual representation of a CPU purpose.</p>
<p><b>Parameters</b></p>
<p><i>purpose</i> - the purpose, whose textual representation is wanted.</p>
<p><b>Returns</b></p>
<p>a constant string like 'general', 'performance', 'efficiency', etc.</p> <h3>int cpu_rdmsr (struct msr_driver_t * handle, uint32_t msr_index, uint64_t * result)</h3>
<p>Reads a Model-Specific Register (MSR) If the CPU has MSRs (as indicated by the CPU_FEATURE_MSR flag), you can read a MSR with the given index by calling this function.</p>
<p>There are several prerequisites you must do before reading MSRs: 1) You must ensure the CPU has RDMSR. Check the CPU_FEATURE_MSR flag in <b>cpu_id_t::flags</b> 2) You must ensure that the CPU implements the specific MSR you intend to read. 3) You must open a MSR-reader driver. RDMSR is a privileged instruction and needs ring-0 access in order to work. This temporary driver is created by calling <b>cpu_msr_driver_open</b></p>
<p><b>Parameters</b></p>
<p><i>handle</i> - a handle to the MSR reader driver, as created by cpu_msr_driver_open
<br/>
<i>msr_index</i> - the numeric ID of the MSR you want to read
<br/>
<i>result</i> - a pointer to a 64-bit integer, where the MSR value is stored</p>
<p><b>Returns</b></p>
<p>zero if successful, and some negative number on error. The error message can be obtained by calling <b>cpuid_error</b>.</p>
<p><b>See also</b></p>
<p><b>cpu_error_t</b></p> <h3>int cpu_rdmsr_range (struct msr_driver_t * handle, uint32_t msr_index, uint8_t highbit, uint8_t lowbit, uint64_t * result)</h3>
<p>Similar to <b>cpu_rdmsr</b>, but extract a range of bits.</p>
<p><b>Parameters</b></p>
<p><i>handle</i> - a handle to the MSR reader driver, as created by cpu_msr_driver_open
<br/>
<i>msr_index</i> - the numeric ID of the MSR you want to read
<br/>
<i>highbit</i> - the high bit in range, must be inferior to 64
<br/>
<i>lowbit</i> - the low bit in range, must be equal or superior to 0
<br/>
<i>result</i> - a pointer to a 64-bit integer, where the MSR value is stored</p>
<p><b>Returns</b></p>
<p>zero if successful, and some negative number on error. The error message can be obtained by calling <b>cpuid_error</b>.</p>
<p><b>See also</b></p>
<p><b>cpu_error_t</b></p> <h3>void cpu_rdtsc (uint64_t * result)</h3>
<p>Executes RDTSC. The RDTSC (ReaD Time Stamp Counter) instruction gives access to an internal 64-bit counter, which usually increments at each clock cycle. This can be used for various timing routines, and as a very precise clock source. It is set to zero on system startup. Beware that may not increment at the same frequency as the CPU. Consecutive calls of RDTSC are, however, guaranteed to return monotonically-increasing values.</p>
<p><b>Parameters</b></p>
<p><i>result</i> - a pointer to a 64-bit unsigned integer, where the TSC value will be stored</p>
<p><b>Note</b></p>
<p>If 100% compatibility is a concern, you must first check if the RDTSC instruction is present (if it is not, your program will crash with 'invalid opcode' exception). Only some very old processors (i486, early AMD K5 and some Cyrix CPUs) lack that instruction - they should have become exceedingly rare these days. To verify RDTSC presence, run <b>cpu_identify()</b> and check flags[CPU_FEATURE_TSC].</p><p>The monotonically increasing nature of the TSC may be violated on SMP systems, if their TSC clocks run at different rate. If the OS doesn't account for that, the TSC drift may become arbitrary large.</p> <h3>int cpu_request_core_type (<b>cpu_purpose_t</b> purpose, struct <b>cpu_raw_data_array_t</b> * raw_array, struct <b>cpu_id_t</b> * data)</h3>
<p>Identifies a given CPU type.</p>
<p><b>Parameters</b></p>
<p><i>purpose</i> - Input - a <b>cpu_purpose_t</b> to request
<br/>
<i>raw_array</i> - Optional input - a pointer to the array of raw CPUID data, which is obtained either by cpuid_get_all_raw_data or cpuid_deserialize_all_raw_data. Can also be NULL, in which case the functions calls cpuid_get_all_raw_data itself.
<br/>
<i>data</i> - Output - the decoded CPU features/info is written here.</p>
<p><b>Returns</b></p>
<p>zero if successful, and some negative number on error (like ERR_NOT_FOUND if CPU type not found). The error message can be obtained by calling <b>cpuid_error</b>.</p>
<p><b>See also</b></p>
<p><b>cpu_error_t</b></p> <h3>void cpu_tsc_mark (struct <b>cpu_mark_t</b> * mark)</h3>
<p>Store TSC and timing info. This function stores the current TSC value and current time info from a precise OS-specific clock source in the <b>cpu_mark_t</b> structure. The sys_clock field contains time with microsecond resolution. The values can later be used to measure time intervals, number of clocks, FPU frequency, etc.</p>
<p><b>See also</b></p>
<p><b>cpu_rdtsc</b></p>
<p><b>Parameters</b></p>
<p><i>mark</i> [out] - a pointer to a <b>cpu_mark_t</b> structure</p> <h3>void cpu_tsc_unmark (struct <b>cpu_mark_t</b> * mark)</h3>
<p>Calculate TSC and timing difference.</p>
<p><b>Parameters</b></p>
<p><i>mark</i> - input/output: a pointer to a <b>cpu_mark_t</b> structure, which has already been initialized by cpu_tsc_mark. The difference in TSC and time will be written here.</p>
<p>This function calculates the TSC and time difference, by obtaining the current TSC and timing values and subtracting the contents of the `mark' structure from them. Results are written in the same structure.</p>
<p>Example:</p>

<pre>...
struct cpu_mark_t mark;
cpu_tsc_mark(&amp;mark);
foo();
cpu_tsc_unmark(&amp;mark);
printf(&quot;Foo finished. Executed in %llu cycles and %llu usecs\n&quot;,
       mark.tsc, mark.sys_clock);
...
</pre> <h3>int cpuid_deserialize_all_raw_data (struct <b>cpu_raw_data_array_t</b> * data, const char * filename)</h3>
<p>Reads all raw CPUID data from file.</p>
<p><b>Parameters</b></p>
<p><i>data</i> - a pointer to <b>cpu_raw_data_array_t</b> structure. The deserialized array data will be written here.
<br/>
<i>filename</i> - the path of the file, containing the serialized raw data. If empty, stdin will be used.</p>
<p><b>Note</b></p>
<p>This function may fail, if the file is created by different version of the library. Also, see the notes on cpuid_serialize_all_raw_data.</p><p>As the memory is dynamically allocated, be sure to call <b>cpuid_free_raw_data_array()</b> after you're done with the data</p> <p><b>Returns</b></p>
<p>zero if successful, and some negative number on error. The error message can be obtained by calling <b>cpuid_error</b>.</p>
<p><b>See also</b></p>
<p><b>cpu_error_t</b></p> <h3>int cpuid_deserialize_raw_data (struct <b>cpu_raw_data_t</b> * data, const char * filename)</h3>
<p>Reads raw CPUID data from file.</p>
<p><b>Parameters</b></p>
<p><i>data</i> - a pointer to <b>cpu_raw_data_t</b> structure. The deserialized data will be written here.
<br/>
<i>filename</i> - the path of the file, containing the serialized raw data. If empty, stdin will be used.</p>
<p><b>Note</b></p>
<p>This function may fail, if the file is created by different version of the library. Also, see the notes on cpuid_serialize_raw_data.</p>
<p><b>Returns</b></p>
<p>zero if successful, and some negative number on error. The error message can be obtained by calling <b>cpuid_error</b>.</p>
<p><b>See also</b></p>
<p><b>cpu_error_t</b></p> <h3>const char * cpuid_error (void)</h3>
<p>Returns textual description of the last error. libcpuid stores an `errno'-style error status, whose description can be obtained with this function.</p>
<p><b>Note</b></p>
<p>This function is not thread-safe</p>
<p><b>See also</b></p>
<p><b>cpu_error_t</b></p> <h3>void cpuid_free_cpu_list (struct <b>cpu_list_t</b> * list)</h3>
<p>Frees a CPU list. This function deletes all the memory associated with a CPU list, as obtained by <b>cpuid_get_cpu_list()</b></p>
<p><b>Parameters</b></p>
<p><i>list</i> - the list to be free()'d.</p> <h3>void cpuid_free_raw_data_array (struct <b>cpu_raw_data_array_t</b> * raw_array)</h3>
<p>Frees a raw array. This function deletes all the memory associated with a raw array, as obtained by <b>cpuid_get_all_raw_data()</b>, <b>cpuid_deserialize_all_raw_data()</b> and <b>cpu_identify_all()</b></p>
<p><b>Parameters</b></p>
<p><i>raw_array</i> - the raw array to be free()'d.</p> <h3>void cpuid_free_system_id (struct <b>system_id_t</b> * system)</h3>
<p>Frees a system ID type. This function deletes all the memory associated with a system ID, as obtained by <b>cpu_identify_all()</b></p>
<p><b>Parameters</b></p>
<p><i>system</i> - the system ID to be free()'d.</p> <h3>int cpuid_get_all_raw_data (struct <b>cpu_raw_data_array_t</b> * data)</h3>
<p>Obtains the raw CPUID data from all CPUs.</p>
<p><b>Parameters</b></p>
<p><i>data</i> - a pointer to <b>cpu_raw_data_array_t</b> structure</p>
<p><b>Note</b></p>
<p>As the memory is dynamically allocated, be sure to call <b>cpuid_free_raw_data_array()</b> after you're done with the data</p>
<p><b>Returns</b></p>
<p>zero if successful, and some negative number on error. The error message can be obtained by calling <b>cpuid_error</b>.</p>
<p><b>See also</b></p>
<p><b>cpu_error_t</b></p> <h3>void cpuid_get_cpu_list (<b>cpu_vendor_t</b> vendor, struct <b>cpu_list_t</b> * list)</h3>
<p>Gets a list of all known CPU names from a specific vendor. This function compiles a list of all known CPU (code)names (i.e. the possible values of <b>cpu_id_t::cpu_codename</b>) for the given vendor.</p>
<p>There are about 100 entries for Intel and AMD, and a few for the other vendors. The list is written out in approximate chronological introduction order of the parts.</p>
<p><b>Parameters</b></p>
<p><i>vendor</i> the vendor to be queried
<br/>
<i>list</i> [out] the resulting list will be written here. On failure, num_entries is set to zero and names to NULL. The error message can be obtained by calling <b>cpuid_error</b>.</p>
<p><b>See also</b></p>
<p><b>cpu_error_t</b> NOTE: As the memory is dynamically allocated, be sure to call <b>cpuid_free_cpu_list()</b> after you're done with the data</p><p><b>cpu_list_t</b></p> <h3>struct <b>cpu_epc_t</b> cpuid_get_epc (int index, const struct <b>cpu_raw_data_t</b> * raw)</h3>
<p>Fetches information about an EPC (Enclave Page Cache) area.</p>
<p><b>Parameters</b></p>
<p><i>index</i> - zero-based index, valid range [0..cpu_id_t.egx.num_epc_sections)
<br/>
<i>raw</i> - a pointer to fetched raw CPUID data. Needed only for testing, you can safely pass NULL here (if you pass a real structure, it will be used for fetching the leaf 12h data if index &lt; 2; otherwise the real CPUID instruction will be used).</p>
<p><b>Returns</b></p>
<p>the requested data. If the CPU doesn't support SGX, or if index &gt;= cpu_id_t.egx.num_epc_sections, both fields of the returned structure will be zeros.</p> <h3><b>hypervisor_vendor_t</b> cpuid_get_hypervisor (struct <b>cpu_raw_data_t</b> * raw, struct <b>cpu_id_t</b> * data)</h3>
<p>Obtains the hypervisor vendor from CPUID from the current CPU.</p>
<p><b>Parameters</b></p>
<p><i>raw</i> - Optional input - a pointer to the raw CPUID data, which is obtained either by cpuid_get_raw_data or cpuid_deserialize_raw_data. Can also be NULL, in which case the functions calls cpuid_get_raw_data itself.
<br/>
<i>data</i> - Optional input - the decoded CPU features/info is written here. Can also be NULL, in which case the functions calls cpu_identify itself.</p>
<p><b>Note</b></p>
<p>If no hypervisor is detected, the hypervisor can be hidden in some cases. Refer to https://github.com/anrieff/libcpuid/issues/90#issuecomment-296568713.</p>
<p><b>Returns</b></p>
<p>HYPERVISOR_UNKNOWN if failed, HYPERVISOR_NONE if no hypervisor detected (or hidden), otherwise the hypervisor vendor type.</p>
<p><b>See also</b></p>
<p><b>hypervisor_vendor_t</b></p> <h3>int cpuid_get_raw_data (struct <b>cpu_raw_data_t</b> * data)</h3>
<p>Obtains the raw CPUID data from the current CPU.</p>
<p><b>Parameters</b></p>
<p><i>data</i> - a pointer to <b>cpu_raw_data_t</b> structure</p>
<p><b>Returns</b></p>
<p>zero if successful, and some negative number on error. The error message can be obtained by calling <b>cpuid_error</b>.</p>
<p><b>See also</b></p>
<p><b>cpu_error_t</b></p> <h3>int cpuid_get_raw_data_core (struct <b>cpu_raw_data_t</b> * data, logical_cpu_t logical_cpu)</h3>
<p>Obtains the raw CPUID data from the specified CPU.</p>
<p><b>Parameters</b></p>
<p><i>data</i> - a pointer to <b>cpu_raw_data_t</b> structure
<br/>
<i>logical_cpu</i> specify the core number. The first core number is 0. The last core number is <b>cpuid_get_total_cpus</b> - 1.</p>
<p><b>Returns</b></p>
<p>zero if successful, and some negative number on error. The error message can be obtained by calling <b>cpuid_error</b>.</p>
<p><b>See also</b></p>
<p><b>cpu_error_t</b></p> <h3>int cpuid_get_total_cpus (void)</h3>
<p>Returns the total number of logical CPU threads (even if CPUID is not present). Under VM, this number (and total_logical_cpus, since they are fetched with the same code) may be nonsensical, i.e. might not equal NumPhysicalCPUs*NumCoresPerCPU*HyperThreading. This is because no matter how many logical threads the host machine has, you may limit them in the VM to any number you like. <b>This</b> is the number returned by <b>cpuid_get_total_cpus()</b>.</p>
<p><b>Returns</b></p>
<p>Number of logical CPU threads available. Equals the <b>cpu_id_t::total_logical_cpus</b>.</p> <h3><b>cpu_vendor_t</b> cpuid_get_vendor (void)</h3>
<p>Obtains the CPU vendor from CPUID from the current CPU.</p>
<p><b>Note</b></p>
<p>The result is cached.</p>
<p><b>Returns</b></p>
<p>VENDOR_UNKNOWN if failed, otherwise the CPU vendor type.</p>
<p><b>See also</b></p>
<p><b>cpu_vendor_t</b></p> <h3>const char * cpuid_lib_version (void)</h3>
<p>Returns the libcpuid version.</p>
<p><b>Returns</b></p>
<p>the string representation of the libcpuid version, like '0.1.1'</p> <h3>int cpuid_present (void)</h3>
<p>Checks if the CPUID instruction is supported.</p>
<p><b>Return values</b></p>
<p><i>1</i> if CPUID is present
<br/>
<i>0</i> the CPU doesn't have CPUID.</p> <h3>int cpuid_serialize_all_raw_data (struct <b>cpu_raw_data_array_t</b> * data, const char * filename)</h3>
<p>Writes all the raw CPUID data to a text file.</p>
<p><b>Parameters</b></p>
<p><i>data</i> - a pointer to <b>cpu_raw_data_array_t</b> structure
<br/>
<i>filename</i> - the path of the file, where the serialized data for all CPUs should be written. If empty, stdout will be used.</p>
<p><b>Note</b></p>
<p>This is intended primarily for debugging. On some processor, which is not currently supported or not completely recognized by cpu_identify_all, one can still successfully get the raw data and write it to a file. libcpuid developers can later import this file and debug the detection code as if running on the actual hardware. The file is simple text format of 'something=value' pairs. Version info is also written, but the format is not intended to be neither backward- nor forward compatible.</p>
<p><b>Returns</b></p>
<p>zero if successful, and some negative number on error. The error message can be obtained by calling <b>cpuid_error</b>.</p>
<p><b>See also</b></p>
<p><b>cpu_error_t</b></p> <h3>int cpuid_serialize_raw_data (struct <b>cpu_raw_data_t</b> * data, const char * filename)</h3>
<p>Writes the raw CPUID data to a text file.</p>
<p><b>Parameters</b></p>
<p><i>data</i> - a pointer to <b>cpu_raw_data_t</b> structure
<br/>
<i>filename</i> - the path of the file, where the serialized data should be written. If empty, stdout will be used.</p>
<p><b>Note</b></p>
<p>This is intended primarily for debugging. On some processor, which is not currently supported or not completely recognized by cpu_identify, one can still successfully get the raw data and write it to a file. libcpuid developers can later import this file and debug the detection code as if running on the actual hardware. The file is simple text format of 'something=value' pairs. Version info is also written, but the format is not intended to be neither backward- nor forward compatible.</p>
<p><b>Returns</b></p>
<p>zero if successful, and some negative number on error. The error message can be obtained by calling <b>cpuid_error</b>.</p>
<p><b>See also</b></p>
<p><b>cpu_error_t</b></p> <h3>void cpuid_set_verbosiness_level (int level)</h3>
<p>Sets the verbosiness level. When the verbosiness level is above zero, some functions might print diagnostic information about what are they doing. The higher the level is, the more detail is printed. Level zero is guaranteed to omit all such output. The output is written using the same machinery as the warnings,</p>
<p><b>See also</b></p>
<p><b>cpuid_set_warn_function()</b></p>
<p><b>Parameters</b></p>
<p><i>level</i> the desired verbosiness level. Useful values 0..2 inclusive</p> <h3>libcpuid_warn_fn_t cpuid_set_warn_function (libcpuid_warn_fn_t warn_fun)</h3>
<p>Sets the warning print function. In some cases, the internal libcpuid machinery would like to emit useful debug warnings. By default, these warnings are written to stderr. However, you can set a custom function that will receive those warnings.</p>
<p><b>Parameters</b></p>
<p><i>warn_fun</i> - the warning function you want to set. If NULL, warnings are disabled. The function takes const char* argument.</p>
<p><b>Returns</b></p>
<p>the current warning function. You can use the return value to keep the previous warning function and restore it at your discretion.</p> <h3>int msr_serialize_raw_data (struct msr_driver_t * handle, const char * filename)</h3>
<p>Writes the raw MSR data to a text file.</p>
<p><b>Parameters</b></p>
<p><i>handle</i> - a handle to the MSR reader driver, as created by cpu_msr_driver_open
<br/>
<i>filename</i> - the path of the file, where the serialized data should be written. If empty, stdout will be used.</p>
<p><b>Note</b></p>
<p>This is intended primarily for debugging. On some processor, which is not currently supported or not completely recognized by cpu_identify, one can still successfully get the raw data and write it to a file. libcpuid developers can later import this file and debug the detection code as if running on the actual hardware. The file is simple text format of 'something=value' pairs. Version info is also written, but the format is not intended to be neither backward- nor forward compatible.</p>
<p><b>Returns</b></p>
<p>zero if successful, and some negative number on error. The error message can be obtained by calling <b>cpuid_error</b>.</p>
<p><b>See also</b></p>
<p><b>cpu_error_t</b></p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libcpuid from the source code.</p>
