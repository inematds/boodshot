# Falhas (mais recente no topo)

| data | o que quebrou | menor correção | tipo |
|---|---|---|---|
| 2026-12-29 | Teste completo por uma sessão nova: a skill não dizia como ligar o ambiente, onde salvar a cena, quantos quadros por segundo, nem como medir; o exemplo de quadros só servia para 2 s | seção "Antes de escrever no Bloodshot", linha de quadros por segundo na ficha e regras de medição | prompt |
| 2026-12-29 | Playbook perdia a pasta do kit no passo 6 e a cópia da skill falhava sem `~/.claude/skills` (achado do revisor) | `export KIT=$PWD` no passo 1 e `mkdir -p` antes da cópia | prompt |
| 2026-12-29 | Compilar o Bloodshot parava em `errno 11 … verify canvas.c` quando os cabeçalhos vinham de uma pasta extra do atalho do clang | juntar os cabeçalhos em `WGPU_HOME/include`, a única pasta extra que o projeto prevê | infra |
| 2026-12-29 | `medir.py` parava porque o último quadro do Bloodshot sai com outra mensagem | ler também a linha `rendered: … in N ms` | prompt |
| 2026-12-29 | Boneco andava agachado | quadril de 0,86 m para 0,895 m | prompt |
