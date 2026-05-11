import React from "react";

export default function CRMLayoutMain({
  showToolbar,
  view,
  csvRef,
  importCSV,
  exportCSV,
  exportPDF,
  openAdd,
  leads,
  pipeline,
  completed,
  fu,
  upcoming,
  pipeVal,
  wonVal,
  openEdit,
  setView,
  filtered,
  search,
  setSearch,
  delLead,
  moveLead,
  toggleDeposit,
  showToast,
  aiMsgs,
  aiInput,
  setAiInput,
  sendAI,
  aiLoading,
  bottomRef,
  modal,
  form,
  setForm,
  saveLead,
  setModal,
  toast,
  setToast,
  Dashboard,
  Pipeline,
  Clients,
  Schedule,
  Marketing,
  CanvaStudio,
  Tools,
  AIView,
  Integrations,
  LeadModal,
  Toast,
}) {
  return (
    <>
      <main style={{ flex: 1, display: "flex", flexDirection: "column", overflow: "hidden" }}>
        {showToolbar && (
          <header style={{ padding: "16px 24px", background: "#fff", borderBottom: "1px solid #e2e8f0", display: "flex", justifyContent: "space-between", alignItems: "center" }}>
            <div style={{ fontWeight: 800, fontSize: 18, color: "#0f172a", textTransform: "capitalize" }}>
              {view}
            </div>
            <div style={{ display: "flex", gap: 10 }}>
              <input type="file" accept=".csv" ref={csvRef} style={{ display: "none" }} onChange={importCSV} />
              <button onClick={() => csvRef.current?.click()} style={{ background: "#f1f5f9", border: "none", borderRadius: 8, padding: "8px 12px", cursor: "pointer", fontWeight: 600 }}>
                Import CSV
              </button>
              <button onClick={exportCSV} style={{ background: "#f1f5f9", border: "none", borderRadius: 8, padding: "8px 12px", cursor: "pointer", fontWeight: 600 }}>
                Export CSV
              </button>
              <button onClick={exportPDF} style={{ background: "#f1f5f9", border: "none", borderRadius: 8, padding: "8px 12px", cursor: "pointer", fontWeight: 600 }}>
                PDF Report
              </button>
              <button onClick={openAdd} style={{ background: "#f59e0b", color: "#fff", border: "none", borderRadius: 8, padding: "8px 12px", cursor: "pointer", fontWeight: 700 }}>
                + Add Lead
              </button>
            </div>
          </header>
        )}

        <div style={{ flex: 1, overflowY: "auto", padding: "24px" }}>
          {view === "dashboard" && <Dashboard leads={leads} pipeline={pipeline} completed={completed} fu={fu} upcoming={upcoming} pipeVal={pipeVal} wonVal={wonVal} openEdit={openEdit} setView={setView} />}
          {view === "pipeline" && <Pipeline leads={pipeline} moveLead={moveLead} openEdit={openEdit} />}
          {view === "clients" && <Clients leads={filtered} search={search} setSearch={setSearch} openEdit={openEdit} onDelete={delLead} />}
          {view === "schedule" && <Schedule upcoming={upcoming} openEdit={openEdit} />}
          {view === "marketing" && <Marketing />}
          {view === "canva" && <CanvaStudio leads={leads} />}
          {view === "tools" && <Tools leads={leads} toggleDeposit={toggleDeposit} showToast={showToast} />}
          {view === "ai" && <AIView msgs={aiMsgs} input={aiInput} setInput={setAiInput} send={sendAI} loading={aiLoading} bottomRef={bottomRef} />}
          {view === "integrations" && <Integrations showToast={showToast} />}
        </div>
      </main>

      {modal && <LeadModal form={form} setForm={setForm} onSave={saveLead} onClose={() => setModal(null)} isEdit={modal !== "add"} />}
      {toast && <Toast msg={toast} onClose={() => setToast(null)} />}
    </>
  );
}
